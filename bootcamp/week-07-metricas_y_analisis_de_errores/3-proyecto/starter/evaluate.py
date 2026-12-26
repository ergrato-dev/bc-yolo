"""Evalúa un detector en val: AP por clase, umbral según el costo y lista de errores.

Uso:
    uv run python evaluate.py --model models/v1.pt --data v1 --cost-false 1 --cost-missed 3

Deja metrics_<name>.json, que va a git, y las fotos con errores en output/errors/<name>.
"""

import argparse
import hashlib
import json
import shutil
from collections import Counter
from pathlib import Path

import cv2
import numpy as np

from boxes import iou
from classifier import read_classes
from dataset import DATASETS_DIR, fingerprint
from metrics import class_ap, match_photo, precision_recall
from predictions import read_detections, read_truths
from thresholds import THRESHOLDS, count_at

LEVELS = np.linspace(0.5, 0.95, 10)


def ap_table(detections, truths, classes) -> dict[str, dict[str, float]]:
    """Devuelve {clase: {"objects": n, "ap50": x, "ap50_95": y}}."""
    # TODO 1: por cada clase, calcula class_ap con cada nivel de LEVELS. "ap50" es el primero y
    # "ap50_95", el promedio de los diez. "objects" cuenta los objetos reales de esa clase.
    # Redondea los dos AP a 4 decimales con round.
    raise NotImplementedError("TODO 1")


def choose_threshold(counts, cost_false, cost_missed) -> float:
    """Elige el umbral más barato. counts es {umbral: (aciertos, falsos, omitidos)}."""
    # TODO 2: el costo de un umbral es falsos * cost_false + omitidos * cost_missed. Busca el menor.
    # Si varios umbrales empatan, ordénalos y devuelve el del medio: ties[len(ties) // 2].
    raise NotImplementedError("TODO 2")


def classify_false(detection, truths) -> str:
    """Explica una detección falsa: "repetida", "clase", "ubicación" o "fondo"."""
    # TODO 3: calcula con iou el mayor IoU de la caja con los objetos de su misma clase y el mayor
    # con los de otras clases (0 si no hay ninguno). Decide en este orden:
    # misma clase >= 0.5 "repetida"; otra clase >= 0.5 "clase"; misma clase >= 0.1 "ubicación"; si no, "fondo".
    raise NotImplementedError("TODO 3")


def make_error(photo, kind, name, score, box) -> dict:
    return {
        "photo": photo,
        "kind": kind,
        "class": name,
        "confidence": None if score is None else round(score, 4),
        "box": [round(value) for value in box],
    }


def find_errors(detections, truths, threshold) -> list[dict]:
    """Devuelve una lista con cada detección falsa y cada objeto omitido."""
    errors = []
    for photo, objects in truths.items():
        kept = [item for item in detections[photo] if item[1] >= threshold]
        matches = match_photo(kept, objects)
        # TODO 4: agrega a errors, con make_error, cada detección de kept cuyo match sea None
        # (su tipo sale de classify_false) y cada objeto cuya posición no esté en matches
        # (tipo "omitido", con None como confianza).
        raise NotImplementedError("TODO 4")
    return errors


def draw_errors(errors, folder: Path, target: Path) -> None:
    """Guarda cada foto con errores. En rojo lo omitido, en amarillo lo falso, con su número en la lista."""
    shutil.rmtree(target, ignore_errors=True)
    target.mkdir(parents=True)
    for photo in sorted({error["photo"] for error in errors}):
        image = cv2.imread(str(folder / "images" / "val" / photo))
        thick = max(2, max(image.shape) // 400)
        for number, error in enumerate(errors, start=1):
            if error["photo"] == photo:
                x1, y1, x2, y2 = error["box"]
                color = (73, 81, 248) if error["kind"] == "omitido" else (34, 153, 210)
                cv2.rectangle(image, (x1, y1), (x2, y2), color, thick)
                cv2.putText(image, str(number), (x1 + thick, y2 - 2 * thick), 0, thick / 2, color, thick)
        cv2.imwrite(str(target / photo), image)


def cost(text: str) -> float:
    value = float(text)
    if not 0 < value < float("inf"):  # también descarta nan
        raise argparse.ArgumentTypeError(f"{text} no es un número mayor que 0")
    return value


def main() -> None:
    parser = argparse.ArgumentParser(description="Evalúa un detector en validación")
    parser.add_argument("--model", type=Path, default=Path("models/v1.pt"), help="archivo de pesos")
    parser.add_argument("--data", default="v1", help="carpeta dentro de datasets")
    parser.add_argument("--name", help="nombre del resultado; si falta, el de --data")
    parser.add_argument("--cost-false", type=cost, default=1.0, help="cuánto cuesta una detección falsa")
    parser.add_argument("--cost-missed", type=cost, default=1.0, help="cuánto cuesta un objeto omitido")
    args = parser.parse_args()
    if not args.model.is_file():
        raise SystemExit(f"No existe {args.model}")
    folder, name = DATASETS_DIR / args.data, args.name or args.data

    truths, detections = read_truths(folder), read_detections(args.model, folder)
    table = ap_table(detections, truths, read_classes())
    counts = {threshold: count_at(detections, truths, threshold) for threshold in THRESHOLDS}
    threshold = choose_threshold(counts, args.cost_false, args.cost_missed)
    hits, false, missed = counts[threshold]
    precision, recall = precision_recall(hits, false, missed)
    errors = find_errors(detections, truths, threshold)
    draw_errors(errors, folder, Path("output/errors") / name)

    report = {
        "name": name,
        "weights_sha256": hashlib.sha256(args.model.read_bytes()).hexdigest(),
        "dataset": {"folder": args.data, "sha256": fingerprint(folder), "photos": len(truths)},
        "map50": round(sum(row["ap50"] for row in table.values()) / len(table), 4),
        "map50_95": round(sum(row["ap50_95"] for row in table.values()) / len(table), 4),
        "classes": table,
        "costs": {"false": args.cost_false, "missed": args.cost_missed},
        "threshold": threshold,
        "hits": hits,
        "false": false,
        "missed": missed,
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "errors": errors,
    }
    Path(f"metrics_{name}.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    for class_name, row in table.items():
        print(f"{class_name:<16} objetos {row['objects']:>3}  AP50 {row['ap50']:.3f}  AP50-95 {row['ap50_95']:.3f}")
    print(f"umbral {threshold}: aciertos {hits}, falsos {false}, omitidos {missed}")
    print("errores:", dict(Counter(error["kind"] for error in errors).most_common()))


if __name__ == "__main__":
    main()
