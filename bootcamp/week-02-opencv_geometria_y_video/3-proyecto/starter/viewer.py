"""Dibuja las detecciones sobre una foto, un video o una cámara.

Uso:
    uv run python viewer.py photos/bus.jpg
    uv run python viewer.py videos/domain.mp4 --every 3
    uv run python viewer.py 0 --max-frames 150

Un número es una cámara. Deja en output/ la copia anotada y un archivo
<nombre>.jsonl con una línea por fotograma procesado.
"""

import argparse
import json
from pathlib import Path

import cv2
from ultralytics import YOLO

from detect import IMAGE_SUFFIXES, MODEL_PATH, OUTPUT_DIR, confidence_value, to_records
from geometry import clip_box

BOX_COLOR = (0, 200, 255)
TEXT_COLOR = (0, 0, 0)


def detect_frame(model, image, conf: float) -> list[dict]:
    """Detecta y devuelve las cajas dentro de los límites de la imagen."""
    # TODO 1: llama a model.predict, convierte el resultado con to_records y
    # pasa cada record["box"] por clip_box. El valor final debe ser una lista.
    raise NotImplementedError("TODO 1")


def draw_records(image, records: list[dict]) -> None:
    """Dibuja las cajas y sus etiquetas sobre la misma imagen."""
    # TODO 2: por cada registro dibuja la caja, un fondo para la etiqueta y el
    # texto "clase 0.88". Si la caja toca el borde superior, la etiqueta va dentro.
    raise NotImplementedError("TODO 2")


def process_image(model, path: Path, conf: float) -> None:
    image = cv2.imread(str(path))
    if image is None:
        raise SystemExit(f"No se pudo leer {path}")
    records = detect_frame(model, image, conf)
    draw_records(image, records)
    cv2.imwrite(str(OUTPUT_DIR / f"{path.stem}_view.jpg"), image)
    with open(OUTPUT_DIR / f"{path.stem}.jsonl", "w", encoding="utf-8") as log:
        write_line(log, 0, 0.0, records)
    print(f"1 imagen procesada, {len(records)} detecciones")


def process_video(model, source, name: str, conf: float, every: int, max_frames: int | None) -> None:
    capture = cv2.VideoCapture(source)
    if not capture.isOpened():
        raise SystemExit(f"No se pudo abrir {source}")
    # Algunas cámaras informan 0 fps: sin este valor el tiempo sería una división por cero.
    fps = capture.get(cv2.CAP_PROP_FPS) or 30
    # TODO 3: recorre los fotogramas hasta que read() falle o se llegue a max_frames.
    #   - Crea el VideoWriter con el tamaño del primer fotograma, en
    #     OUTPUT_DIR / f"{name}_view.mp4".
    #   - Detecta solo si el índice es múltiplo de every, y en ese caso llama a
    #     write_line con el índice y su segundo. El archivo es OUTPUT_DIR / f"{name}.jsonl".
    #   - Entre detecciones, dibuja las últimas cajas conocidas.
    #   - Escribe todos los fotogramas y cierra capture y writer al final.
    #   - Si no llegó ningún fotograma, termina con un mensaje.
    raise NotImplementedError("TODO 3")


def write_line(log, frame: int, time_s: float, records: list[dict]) -> None:
    line = {"frame": frame, "time_s": round(time_s, 3), "detections": records}
    log.write(json.dumps(line, ensure_ascii=False) + "\n")


def positive_int(text: str) -> int:
    if not text.isdecimal() or int(text) < 1:
        raise argparse.ArgumentTypeError(f"{text} no es un entero mayor que 0")
    return int(text)


def main() -> None:
    parser = argparse.ArgumentParser(description="Visor de detecciones")
    parser.add_argument("source", help="foto, video o número de cámara")
    parser.add_argument("--conf", type=confidence_value, default=0.25, help="umbral entre 0 y 1")
    parser.add_argument("--every", type=positive_int, default=1, help="detecta cada N fotogramas")
    parser.add_argument("--max-frames", type=positive_int, help="se detiene tras N fotogramas")
    args = parser.parse_args()

    path = Path(args.source)
    is_camera = args.source.isdecimal()
    if not is_camera and not path.is_file():
        raise SystemExit(f"No existe el archivo {path}")

    OUTPUT_DIR.mkdir(exist_ok=True)
    model = YOLO(MODEL_PATH)
    if path.suffix.lower() in IMAGE_SUFFIXES:
        process_image(model, path, args.conf)
    else:
        source = int(args.source) if is_camera else str(path)
        name = f"camera{args.source}" if is_camera else path.stem
        process_video(model, source, name, args.conf, args.every, args.max_frames)


if __name__ == "__main__":
    main()
