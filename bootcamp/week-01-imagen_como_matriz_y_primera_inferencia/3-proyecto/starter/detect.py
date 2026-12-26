"""Detecta objetos en todas las fotos de una carpeta.

Uso:
    uv run python detect.py photos/domain --conf 0.25

Deja en output/ una copia anotada de cada foto y detections.json con todas
las cajas. Las semanas siguientes leen ese JSON: no cambies sus claves.
"""

import argparse
import json
from pathlib import Path

import cv2
from ultralytics import YOLO

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png"}
MODEL_PATH = "models/yolo26n.pt"
OUTPUT_DIR = Path("output")


def confidence_value(text: str) -> float:
    """Convierte el texto de --conf y rechaza lo que no esté entre 0 y 1."""
    # TODO 2: convierte text a float. Si no es un número, o si queda fuera de
    # 0 a 1, lanza argparse.ArgumentTypeError con un mensaje claro.
    raise NotImplementedError("TODO 2")


def find_images(folder: Path) -> list[Path]:
    """Devuelve las fotos de la carpeta, en orden alfabético."""
    # TODO 3: recorre folder.iterdir() y quédate con los archivos cuya
    # extensión, en minúsculas, esté en IMAGE_SUFFIXES.
    raise NotImplementedError("TODO 3")


def to_records(result) -> list[dict]:
    """Convierte las cajas de un resultado en diccionarios que JSON acepta."""
    # TODO 4: por cada caja crea un diccionario con class_name (texto),
    # confidence (float con 4 decimales) y box (lista de 4 enteros x1, y1, x2, y2).
    raise NotImplementedError("TODO 4")


def main() -> None:
    parser = argparse.ArgumentParser(description="Detecta objetos en una carpeta de fotos")
    parser.add_argument("folder", type=Path, help="carpeta con las fotos")
    parser.add_argument("--conf", type=confidence_value, default=0.25, help="umbral entre 0 y 1")
    args = parser.parse_args()

    if not args.folder.is_dir():
        raise SystemExit(f"No existe la carpeta {args.folder}")
    paths = find_images(args.folder)
    if not paths:
        raise SystemExit(f"No hay fotos JPG o PNG en {args.folder}")

    OUTPUT_DIR.mkdir(exist_ok=True)
    model = YOLO(MODEL_PATH)
    images = []
    for path in paths:
        # TODO 5: lee la foto con cv2.imread y termina con un mensaje si es None.
        # Llama a model.predict con conf=args.conf y agrega a images un diccionario
        # con file, width, height y detections. Guarda result.plot() en OUTPUT_DIR
        # con el mismo nombre de la foto.
        raise NotImplementedError("TODO 5")

    report = {"model": MODEL_PATH, "confidence": args.conf, "images": images}
    (OUTPUT_DIR / "detections.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"{len(images)} fotos procesadas. Resultado en {OUTPUT_DIR}/detections.json")


if __name__ == "__main__":
    main()
