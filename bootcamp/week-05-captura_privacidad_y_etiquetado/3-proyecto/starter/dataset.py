"""Construye un dataset para YOLO a partir de una exportación de Label Studio.

Uso:
    uv run python dataset.py photos/export/v1 --version v1 --seed 0

Lee photos/clean y las etiquetas exportadas. Deja en datasets/v1 las fotos y las
etiquetas separadas en train, val y test, con su data.yaml, y resume el
resultado en dataset_v1.json, que sí va a git.
"""

import argparse
import hashlib
import json
import random
import re
import shutil
from collections import Counter
from pathlib import Path

from classifier import read_classes
from detect import find_images
from yolo_export import read_export

CLEAN_DIR = Path("photos/clean")
DATASETS_DIR = Path("datasets")
SPLITS = ("train", "val", "test")
TEST_SHARE = 0.1
VAL_SHARE = 0.2


def count_sessions(names: list[str]) -> dict[str, int]:
    """Cuenta las fotos de cada sesión. La sesión es lo que va antes de "__"."""
    # TODO 1: devuelve {sesión: cantidad de fotos}. name.split("__", 1)[0] da la sesión.
    raise NotImplementedError("TODO 1")


def split_sessions(counts: dict[str, int], seed: int) -> dict[str, str]:
    """Asigna cada sesión completa a train, val o test. La misma semilla da el mismo reparto."""
    # TODO 2: ordena los nombres y mézclalos con random.Random(seed).shuffle.
    # Recórrelos: la sesión va a test mientras test tenga menos de TEST_SHARE del
    # total de fotos; después a val, mientras tenga menos de VAL_SHARE; el resto, a train.
    raise NotImplementedError("TODO 2")


def find_problems(labels: dict, photo_names: list[str], classes: list[str]) -> list[str]:
    """Devuelve un mensaje por cada problema. Una lista vacía significa que todo está bien."""
    # TODO 3: informa estos cuatro casos, con el nombre de la foto en el mensaje:
    # a) una foto de photo_names que no está en labels
    # b) una foto de labels que no está en photo_names
    # c) una caja cuya clase no está en classes
    # d) una caja con el centro fuera de 0 a 1, o con ancho o alto fuera de (0, 1]
    raise NotImplementedError("TODO 3")


def to_label_text(boxes: list, classes: list[str]) -> str:
    """Escribe una línea "clase cx cy w h" por caja. El número es la posición en classes."""
    # TODO 4: une una línea por caja, con 6 decimales y terminada en salto de línea.
    # Sin cajas, devuelve "".
    raise NotImplementedError("TODO 4")


def fingerprint(folder: Path) -> str:
    """Huella SHA-256 de todas las fotos y etiquetas: si algo cambia, la huella cambia."""
    digest = hashlib.sha256()
    for path in sorted(folder.glob("*/*/*.*")):
        digest.update(path.relative_to(folder).as_posix().encode())
        digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def build(export: Path, version: str, seed: int) -> None:
    classes = read_classes()
    names = [path.name for path in find_images(CLEAN_DIR)] if CLEAN_DIR.is_dir() else []
    if not names:
        raise SystemExit(f"No hay fotos en {CLEAN_DIR}: ejecuta clean_photos.py")
    labels = read_export(export)
    problems = find_problems(labels, names, classes)
    if problems:
        raise SystemExit("\n".join(problems))

    sessions = split_sessions(count_sessions(names), seed)
    boxes = {split: Counter() for split in SPLITS}
    for name in names:
        boxes[sessions[name.split("__", 1)[0]]].update(class_name for class_name, _ in labels[name])
    for split in SPLITS:
        missing = [name for name in classes if not boxes[split][name]]
        if missing:
            raise SystemExit(f"{split} no tiene {', '.join(missing)}: prueba otra --seed o toma más sesiones")

    folder = DATASETS_DIR / version
    if folder.exists():
        shutil.rmtree(folder)
    for split in SPLITS:
        (folder / "images" / split).mkdir(parents=True)
        (folder / "labels" / split).mkdir(parents=True)
    for name in names:
        split = sessions[name.split("__", 1)[0]]
        # TODO 5: copia la foto a images/<split> con shutil.copyfile y escribe su
        # etiqueta en labels/<split>, con el mismo nombre y extensión .txt.
        raise NotImplementedError("TODO 5")

    # Sin "path", Ultralytics busca las fotos junto a data.yaml: sirve igual aquí y en Colab.
    lines = [f"{split}: images/{split}" for split in SPLITS] + ["names:"]
    # JSON es YAML válido: las comillas protegen nombres como "no" o "cinta: azul".
    lines += [f"  {number}: {json.dumps(name, ensure_ascii=False)}" for number, name in enumerate(classes)]
    (folder / "data.yaml").write_text("\n".join(lines) + "\n", encoding="utf-8")

    summary = {
        "version": version,
        "seed": seed,
        "classes": classes,
        "sessions": dict(sorted(sessions.items())),
        "photos": {split: len(find_images(folder / "images" / split)) for split in SPLITS},
        "boxes": {split: {name: boxes[split][name] for name in classes} for split in SPLITS},
        "sha256": fingerprint(folder),
    }
    Path(f"dataset_{version}.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    for split in SPLITS:
        print(f"{split:<5} {summary['photos'][split]:>3} fotos  {summary['boxes'][split]}")
    print(f"huella: {summary['sha256'][:12]}")


def version_name(text: str) -> str:
    # La versión forma una ruta que se borra y se vuelve a crear: solo se acepta v1, v2, v3...
    if not re.fullmatch(r"v[1-9][0-9]*", text):
        raise argparse.ArgumentTypeError(f"{text} no es una versión como v1")
    return text


def main() -> None:
    parser = argparse.ArgumentParser(description="Construye un dataset para YOLO")
    parser.add_argument("export", type=Path, help="carpeta con la exportación descomprimida")
    parser.add_argument("--version", type=version_name, default="v1", help="v1, v2, v3...")
    parser.add_argument("--seed", type=int, default=0, help="semilla del reparto")
    args = parser.parse_args()
    build(args.export, args.version, args.seed)


if __name__ == "__main__":
    main()
