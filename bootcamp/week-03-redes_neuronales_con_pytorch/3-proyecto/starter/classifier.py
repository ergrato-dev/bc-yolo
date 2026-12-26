"""Entrena y usa un clasificador de recortes de tu dominio.

Uso:
    uv run python classifier.py train
    uv run python classifier.py predict photos/crops/val/taza/mesa_01.jpg

Lee photos/crops/train y photos/crops/val, con una carpeta por clase. Deja los
pesos en models/classifier.pt y las medidas en output/classifier.json.
"""

import argparse
import json
import tomllib
from collections import Counter
from pathlib import Path

import cv2
import torch
from torch.utils.data import DataLoader, TensorDataset

from detect import find_images
from geometry import letterbox
from shapes import SIZE, build_model, evaluate, train_epoch

CROPS_DIR = Path("photos/crops")
MODEL_PATH = Path("models/classifier.pt")
METRICS_PATH = Path("output/classifier.json")


def read_classes() -> list[str]:
    """Devuelve los nombres de las clases de domain.toml, en orden alfabético."""
    with open("domain.toml", "rb") as file:
        return sorted(item["name"] for item in tomllib.load(file)["classes"])


def crop_to_tensor(path: Path) -> torch.Tensor:
    """Convierte un recorte en un tensor (3, SIZE, SIZE) con valores de 0 a 1."""
    # TODO 1: lee la foto y termina con un mensaje si es None. Pásala por
    # letterbox con SIZE, cambia BGR a RGB, mueve los canales al inicio y divide entre 255.
    raise NotImplementedError("TODO 1")


def load_split(split: str, classes: list[str]) -> TensorDataset:
    """Lee los recortes de train o val. La etiqueta es la posición de la clase."""
    images, labels = [], []
    for label, name in enumerate(classes):
        folder = CROPS_DIR / split / name
        paths = find_images(folder) if folder.is_dir() else []
        if not paths:
            raise SystemExit(f"No hay recortes en {folder}")
        images.extend(crop_to_tensor(path) for path in paths)
        labels.extend([label] * len(paths))
    return TensorDataset(torch.stack(images), torch.tensor(labels))


def majority_accuracy(train_labels: list[int], val_labels: list[int]) -> float:
    """Exactitud en validación de responder siempre la clase más común de train."""
    # TODO 2: busca la clase más repetida en train_labels (Counter te ayuda) y
    # devuelve qué fracción de val_labels es de esa clase.
    raise NotImplementedError("TODO 2")


def train(epochs: int, rate: float) -> None:
    classes = read_classes()
    train_data, val_data = load_split("train", classes), load_split("val", classes)
    baseline = majority_accuracy(train_data.tensors[1].tolist(), val_data.tensors[1].tolist())

    torch.manual_seed(0)
    model = build_model(len(classes))
    optimizer = torch.optim.SGD(model.parameters(), lr=rate)
    train_loader = DataLoader(train_data, batch_size=16, shuffle=True)
    val_loader = DataLoader(val_data, batch_size=16)
    MODEL_PATH.parent.mkdir(exist_ok=True)
    METRICS_PATH.parent.mkdir(exist_ok=True)

    history, best = [], None
    for epoch in range(1, epochs + 1):
        # TODO 3: llama a train_epoch y a evaluate. Agrega a history un diccionario
        # con epoch, train_loss, val_loss y accuracy. Si val_loss es la menor hasta
        # ahora, guarda ese diccionario en best y escribe en MODEL_PATH otro con
        # classes y weights, como en train_shapes.py.
        raise NotImplementedError("TODO 3")

    if best is None:
        raise SystemExit("La pérdida nunca fue un número: baja la tasa con --rate")
    metrics = {"classes": classes, "baseline": baseline, "best": best, "history": history}
    METRICS_PATH.write_text(json.dumps(metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"recortes: {len(train_data)} de entrenamiento y {len(val_data)} de validación")
    print(f"responder siempre lo mismo: exactitud {baseline:.2f}")
    print(f"mejor época: {best['epoch']}, exactitud {best['accuracy']:.2f}")


def load_model():
    """Devuelve el modelo guardado y sus clases."""
    if not MODEL_PATH.is_file():
        raise SystemExit(f"No existe {MODEL_PATH}: ejecuta primero classifier.py train")
    # weights_only impide que un archivo de pesos manipulado ejecute código al abrirse.
    saved = torch.load(MODEL_PATH, weights_only=True)
    model = build_model(len(saved["classes"]))
    model.load_state_dict(saved["weights"])
    model.eval()
    return model, saved["classes"]


def predict(path: Path) -> dict[str, float]:
    """Devuelve la probabilidad de cada clase, de mayor a menor."""
    model, classes = load_model()
    # TODO 4: convierte el recorte, agrega la dimensión del lote y aplica softmax
    # sin calcular gradientes. Devuelve {clase: probabilidad} de mayor a menor.
    raise NotImplementedError("TODO 4")


def positive_int(text: str) -> int:
    if not text.isdecimal() or int(text) < 1:
        raise argparse.ArgumentTypeError(f"{text} no es un entero mayor que 0")
    return int(text)


def positive_float(text: str) -> float:
    try:
        value = float(text)
    except ValueError:
        value = 0.0
    if not 0 < value < float("inf"):  # también descarta nan
        raise argparse.ArgumentTypeError(f"{text} no es un número mayor que 0")
    return value


def main() -> None:
    parser = argparse.ArgumentParser(description="Clasificador de recortes")
    commands = parser.add_subparsers(dest="command", required=True)
    train_parser = commands.add_parser("train", help="entrena con photos/crops")
    train_parser.add_argument("--epochs", type=positive_int, default=100, help="vueltas a los datos")
    train_parser.add_argument("--rate", type=positive_float, default=0.02, help="tasa de aprendizaje")
    predict_parser = commands.add_parser("predict", help="clasifica un recorte")
    predict_parser.add_argument("image", type=Path, help="ruta del recorte")
    args = parser.parse_args()

    if args.command == "train":
        train(args.epochs, args.rate)
        return
    if not args.image.is_file():
        raise SystemExit(f"No existe el archivo {args.image}")
    for name, probability in predict(args.image).items():
        print(f"{name}: {probability:.3f}")


if __name__ == "__main__":
    main()
