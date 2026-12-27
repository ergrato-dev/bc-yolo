"""Compara dos modelos entrenados en las mismas condiciones y recomienda uno.

Uso:
    uv run python compare.py --max-ms 100 --min-gain 0.02

Lee los registros de entrenamiento y las métricas de nano y small, mide su
velocidad en este equipo y deja el resultado en comparison.json.
"""

import argparse
import hashlib
import json
from pathlib import Path
from statistics import median

import torch
from ultralytics import YOLO

from architecture import count_parameters
from latency import measure

# Por cada modelo: registro de entrenamiento, pesos, métricas en val y métricas en fotos difíciles.
MODELS = {
    "nano": ("model_v1.json", "models/v1.pt", "metrics_v1.json", "metrics_hard.json"),
    "small": ("model_small.json", "models/small.pt", "metrics_small.json", "metrics_small_hard.json"),
}


def read_json(path: str) -> dict:
    if not Path(path).is_file():
        raise SystemExit(f"No existe {path}: revisa los pasos 3 y 4 del proyecto")
    return json.loads(Path(path).read_text(encoding="utf-8"))


def find_differences(first: dict, second: dict) -> list[str]:
    """Compara dos registros de train.py. Una lista vacía significa que la comparación es justa."""
    # TODO 1: devuelve una lista con "dataset" si cambia first["dataset"]["sha256"], y con el
    # nombre de cada opción de first["settings"] que tenga otro valor en second.
    raise NotImplementedError("TODO 1")


def compare_missed(first: list[dict], second: list[dict]) -> dict[str, int]:
    """Compara los omitidos de dos listas de errores: comunes, recuperados y nuevos."""
    # TODO 2: de cada lista toma los errores con "kind" igual a "omitido" y forma un conjunto
    # de parejas (error["photo"], tuple(error["box"])). Devuelve cuántos hay en "both" (los
    # dos), "recovered" (solo en first) y "new" (solo en second).
    raise NotImplementedError("TODO 2")


def choose(models: dict[str, dict], max_ms: float, min_gain: float) -> str | None:
    """Elige un modelo. models tiene, por nombre, "ms" y "map50_95"."""
    # TODO 3: conserva los modelos con "ms" menor o igual que max_ms. Si no queda ninguno,
    # devuelve None. Empieza con el más rápido y cámbialo por uno más lento solo si su
    # "map50_95" supera al elegido en min_gain o más.
    raise NotImplementedError("TODO 3")


def measure_model(name: str) -> dict:
    """Reúne las notas, el tamaño y la velocidad de un modelo."""
    record_path, weights, val_path, hard_path = MODELS[name]
    record, val, hard = read_json(record_path), read_json(val_path), read_json(hard_path)
    sha256 = hashlib.sha256(Path(weights).read_bytes()).hexdigest()
    if not sha256 == record["weights_sha256"] == val["weights_sha256"] == hard["weights_sha256"]:
        raise SystemExit(f"{weights}, {record_path}, {val_path} y {hard_path} no son del mismo modelo")
    network = YOLO(weights).model.eval()
    parameters = count_parameters(network)
    times = measure(network.fuse(verbose=False), record["settings"]["imgsz"])
    return {
        "weights_sha256": sha256,
        "parameters": parameters,
        "ms": round(median(times), 1),
        "map50": val["map50"],
        "map50_95": val["map50_95"],
        "hard_map50": hard["map50"],
        "hard_map50_95": hard["map50_95"],
        "hard_missed": hard["missed"],
        "hard_false": hard["false"],
    }


def positive(text: str) -> float:
    value = float(text)
    if not 0 < value < float("inf"):  # también descarta nan
        raise argparse.ArgumentTypeError(f"{text} no es un número mayor que 0")
    return value


def main() -> None:
    parser = argparse.ArgumentParser(description="Compara nano y small")
    parser.add_argument("--max-ms", type=positive, required=True, help="milisegundos por imagen que aceptas")
    parser.add_argument("--min-gain", type=positive, default=0.02, help="mAP50-95 que debe ganar el modelo grande")
    args = parser.parse_args()

    differences = find_differences(*(read_json(files[0]) for files in MODELS.values()))
    if differences:
        raise SystemExit(f"No se pueden comparar: cambia {', '.join(differences)}")
    models = {name: measure_model(name) for name in MODELS}
    missed = compare_missed(*(read_json(files[3])["errors"] for files in MODELS.values()))
    choice = choose(models, args.max_ms, args.min_gain)
    result = {
        "device": f"CPU, {torch.get_num_threads()} hilos",
        "max_ms": args.max_ms,
        "min_gain": args.min_gain,
        "models": models,
        "hard_missed": missed,
        "choice": choice,
    }
    Path("comparison.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    for name, row in models.items():
        print(
            f"{name:<6} {row['parameters'] / 1e6:5.1f} M  {row['ms']:6.1f} ms  mAP50-95 {row['map50_95']:.3f}"
            f"  difíciles {row['hard_map50_95']:.3f}  omitidos {row['hard_missed']}  falsos {row['hard_false']}"
        )
    print(f"omitidos en difíciles: {missed['both']} comunes, {missed['recovered']} recuperados, {missed['new']} nuevos")
    print(f"elección: {choice or 'ninguno cumple el tiempo'}")


if __name__ == "__main__":
    main()
