"""Limpia las cajas del detector con tu NMS y compara con el de torchvision.

Uso:
    uv run python nms_compare.py --conf 0.25 --iou 0.5

Usa photos/bus.jpg y las fotos de photos/domain. Deja en output/nms_*.png una copia
de cada foto, con las cajas borradas en gris y las que quedan en azul, y las
medidas en output/nms.json.
"""

import argparse
import json
from pathlib import Path

import cv2
import torch
from torchvision.ops import batched_nms

from boxes import nms_by_class
from detect import confidence_value, find_images
from raw_output import load_network, raw_predictions

OUTPUT_DIR = Path("output")
KEPT, REMOVED = (255, 166, 88), (150, 150, 150)  # BGR


def reference_nms(boxes, scores, classes, threshold) -> list[int]:
    """El NMS por clase de torchvision, para comparar."""
    kept = batched_nms(
        torch.from_numpy(boxes), torch.from_numpy(scores).double(), torch.from_numpy(classes), threshold
    )
    return kept.tolist()


def clean(boxes, scores, classes, threshold) -> tuple[list[int], dict]:
    """Devuelve las posiciones que quedan y un resumen con before, after y match."""
    # TODO 5: llama a nms_by_class y a reference_nms con los mismos datos. En el resumen,
    # before y after son cantidades de cajas y match dice si ambos eligieron las mismas.
    raise NotImplementedError("TODO 5")


def draw(image, boxes, keep) -> None:
    """Dibuja primero las borradas, para que las que quedan se vean encima."""
    removed = set(range(len(boxes))) - set(keep)
    for positions, color, width in ((removed, REMOVED, 1), (keep, KEPT, 3)):
        for i in positions:
            x1, y1, x2, y2 = (round(value) for value in boxes[i].tolist())
            cv2.rectangle(image, (x1, y1), (x2, y2), color, width)


def main() -> None:
    parser = argparse.ArgumentParser(description="Compara tu NMS con el de torchvision")
    parser.add_argument("--conf", type=confidence_value, default=0.25, help="confianza mínima, de 0 a 1")
    parser.add_argument("--iou", type=confidence_value, default=0.5, help="IoU máximo entre cajas, de 0 a 1")
    args = parser.parse_args()

    network, _ = load_network()
    OUTPUT_DIR.mkdir(exist_ok=True)
    images = []
    for path in [Path("photos/bus.jpg"), *find_images(Path("photos/domain"))]:
        image = cv2.imread(str(path))
        if image is None:
            raise SystemExit(f"No se pudo leer {path}")
        boxes, scores, classes = raw_predictions(network, image, args.conf)
        keep, summary = clean(boxes, scores, classes, args.iou)
        images.append({"file": path.name, **summary})
        draw(image, boxes, keep)
        cv2.imwrite(str(OUTPUT_DIR / f"nms_{path.stem}.png"), image)
        print(f"{path.name}: {summary['before']} cajas, quedan {summary['after']}, igual que torchvision: {summary['match']}")

    report = {"confidence": args.conf, "iou": args.iou, "images": images}
    (OUTPUT_DIR / "nms.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
