"""Mide cada entrenamiento de experiments.toml en las fotos de val y en las difíciles.

Uso:
    uv run python score_runs.py

Deja scores.json en la carpeta de cada entrenamiento.
"""

import json
from pathlib import Path

from ablation import read_plan, run_name
from classifier import read_classes
from dataset import DATASETS_DIR, fingerprint
from evaluate import ap_table
from predictions import read_detections, read_truths
from train import file_hash

FOLDERS = ("v1", "hard")


def score(weights):
    """Notas de un modelo en cada carpeta de fotos."""
    result = {"weights_sha256": file_hash(weights), "folders": {}}
    for folder in FOLDERS:
        path = DATASETS_DIR / folder
        table = ap_table(read_detections(weights, path), read_truths(path), read_classes())
        result["folders"][folder] = {
            "photos_sha256": fingerprint(path),
            "map50": round(sum(row["ap50"] for row in table.values()) / len(table), 4),
            "map50_95": round(sum(row["ap50_95"] for row in table.values()) / len(table), 4),
        }
    return result


def main():
    plan = read_plan()
    for item in plan["experiments"]:
        for seed in plan["seeds"]:
            folder = Path("runs") / run_name(item["name"], seed)
            result = score(folder / "weights/best.pt")
            (folder / "scores.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
            notes = "  ".join(f"{name} {row['map50_95']:.3f}" for name, row in result["folders"].items())
            print(f"{folder.name:<14} {notes}")


if __name__ == "__main__":
    main()
