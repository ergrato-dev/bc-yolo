"""Entrena un detector con un dataset verificado y deja registrado cómo se hizo.

Uso:
    uv run python train.py --name v1 --data v1 --epochs 100

Si el entrenamiento se cortó, el mismo comando lo reanuda. Deja en
runs/<name> los pesos, las curvas y model.json, el registro que va a git.
"""

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

import torch
import ultralytics
from ultralytics import YOLO

from dataset import DATASETS_DIR, fingerprint

BASE = Path("models/yolo26n.pt")


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_dataset(version: str) -> dict:
    """Devuelve el resumen del dataset si los archivos coinciden con su huella."""
    # TODO 1: lee dataset_<version>.json. Si fingerprint(DATASETS_DIR / version) no es
    # igual a su "sha256", termina con SystemExit y un mensaje. Si es igual, devuelve el resumen.
    raise NotImplementedError("TODO 1")


def next_step(last: Path) -> str:
    """Decide qué hacer según last.pt: "start", "resume" o "finished"."""
    # TODO 2: si last no existe, "start". Si existe, ábrelo con
    # torch.load(last, map_location="cpu", weights_only=False) y mira checkpoint["epoch"]:
    # -1 significa "finished"; cualquier otro valor, "resume".
    # weights_only=False puede ejecutar código del archivo: úsalo solo con pesos que creaste tú.
    raise NotImplementedError("TODO 2")


def read_history(path: Path) -> list[dict]:
    """Lee results.csv y devuelve una fila por época, con nombres cortos."""
    columns = {
        "train_box": "train/box_loss",
        "train_cls": "train/cls_loss",
        "val_box": "val/box_loss",
        "val_cls": "val/cls_loss",
        "map50": "metrics/mAP50(B)",
        "map50_95": "metrics/mAP50-95(B)",
    }
    # TODO 3: recorre csv.DictReader(file). Por cada fila arma un diccionario con "epoch"
    # como int y cada nombre corto de columns como float.
    raise NotImplementedError("TODO 3")


def best_row(history: list[dict]) -> dict:
    """Devuelve la época con mayor map50_95. Si hay empate, la última."""
    # TODO 4: usa max con key. La clave puede ser una tupla: (nota, época).
    raise NotImplementedError("TODO 4")


def train(args: argparse.Namespace, folder: Path) -> None:
    """Empieza un entrenamiento nuevo en folder."""
    # TODO 5: carga BASE con YOLO y llama a train con: data (la ruta de data.yaml, como
    # texto), epochs, imgsz, batch, patience y seed de args, project=str(folder.parent),
    # name=folder.name, exist_ok=True y workers=2.
    raise NotImplementedError("TODO 5")


def write_record(args: argparse.Namespace, folder: Path, dataset: dict) -> dict:
    """Guarda en model.json con qué se entrenó, qué salió y cómo reconocer los pesos."""
    history = read_history(folder / "results.csv")
    used = YOLO(folder / "weights/best.pt").ckpt["train_args"]
    record = {
        "name": args.name,
        "base": {"file": BASE.name, "sha256": file_hash(BASE)},
        "dataset": {"version": dataset["version"], "sha256": dataset["sha256"], "classes": dataset["classes"]},
        "settings": {key: used[key] for key in ("epochs", "imgsz", "batch", "patience", "seed")},
        "epochs_run": len(history),
        "first": history[0],
        "best": best_row(history),
        "last": history[-1],
        "weights_sha256": file_hash(folder / "weights/best.pt"),
        "environment": {
            "ultralytics": ultralytics.__version__,
            "torch": torch.__version__,
            "device": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "cpu",
        },
    }
    (folder / "model.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return record


def version_name(text: str) -> str:
    # El nombre forma una ruta: solo se aceptan letras, números, guion y guion bajo.
    if not re.fullmatch(r"[A-Za-z0-9_-]+", text):
        raise argparse.ArgumentTypeError(f"{text} solo puede tener letras, números, - y _")
    return text


def main() -> None:
    parser = argparse.ArgumentParser(description="Entrena un detector")
    parser.add_argument("--name", type=version_name, default="v1", help="nombre del modelo")
    parser.add_argument("--data", type=version_name, default="v1", help="versión del dataset")
    parser.add_argument("--epochs", type=int, default=100)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--batch", type=int, default=16)
    parser.add_argument("--patience", type=int, default=30, help="épocas sin mejorar antes de parar")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--project", type=Path, default=Path("runs"), help="carpeta de resultados")
    args = parser.parse_args()

    dataset = load_dataset(args.data)
    # Absoluta: con una ruta relativa, Ultralytics antepone runs/detect.
    folder = (args.project / args.name).resolve()
    last = folder / "weights/last.pt"
    step = next_step(last)
    print(f"dataset {dataset['version']} verificado, huella {dataset['sha256'][:12]}")
    print({"start": "entrenamiento nuevo", "resume": "reanudo", "finished": "ya estaba terminado"}[step], folder)
    if step == "start":
        train(args, folder)
    elif step == "resume":
        # save_dir: la carpeta puede haber cambiado de lugar desde el corte.
        YOLO(last).train(resume=True, save_dir=str(folder))
    record = write_record(args, folder, dataset)
    best = record["best"]
    print(f"mejor época: {best['epoch']} de {record['epochs_run']}, mAP50 {best['map50']:.2f}, mAP50-95 {best['map50_95']:.2f}")


if __name__ == "__main__":
    main()
