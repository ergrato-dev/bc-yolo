"""Guarda los experimentos en PostgreSQL, los resume y decide si alguno ganó.

Uso:
    uv run --env-file tracking/.env python tracker.py --target hard --guard v1 --min-gain 0.02

Lee experiments.toml y runs/. Deja experiments.csv y decision.json, que van a git.
"""

import argparse
import csv
import json
from pathlib import Path

import psycopg
from psycopg.types.json import Jsonb

from ablation import read_plan, run_name
from train import file_hash

ROWS = """
SELECT experiment.name, run.seed, evaluation.folder, evaluation.map50, evaluation.map50_95, run.weights_sha256
FROM evaluation
JOIN run ON run.id = evaluation.run_id
JOIN experiment ON experiment.id = run.experiment_id
ORDER BY experiment.id, run.seed, evaluation.folder
"""

# TODO 2: completa la consulta. Une las tres tablas como en ROWS, deja solo las notas de la
# carpeta que llega en %s y devuelve una fila por experimento, ordenadas por experiment.id, con:
# nombre, cuántos entrenamientos hay, media, mínimo y máximo de map50_95.
SUMMARY = """
SELECT 'TODO 2'
WHERE %s IS NULL
"""


def check_run(record: dict, scores: dict, weights_sha256: str, common: dict, changes: dict, seed: int) -> list[str]:
    """Devuelve qué no coincide con el plan. Una lista vacía significa que se puede registrar."""
    # TODO 1: compara lo que se entrenó con lo que pide el plan. Devuelve una lista con:
    # - cada clave de changes cuyo valor sea distinto en record["tuning"]
    # - cada clave de common cuyo valor sea distinto en record["settings"], salvo dos:
    #   "data" se compara con record["dataset"]["version"], y "base", que es una ruta, compara
    #   solo el nombre del archivo, Path(...).name, con record["base"]["file"]
    # - "seed", si record["settings"]["seed"] no es seed
    # - "weights", si no son iguales weights_sha256, record["weights_sha256"] y scores["weights_sha256"]
    raise NotImplementedError("TODO 1")


def save_run(connection: psycopg.Connection, experiment: dict, seed: int, record: dict, scores: dict) -> None:
    """Guarda un entrenamiento y sus notas. Si ya estaba, lo reemplaza."""
    experiment_id = connection.execute(
        """
        INSERT INTO experiment (name, hypothesis, changes) VALUES (%s, %s, %s)
        ON CONFLICT (name) DO UPDATE SET hypothesis = excluded.hypothesis, changes = excluded.changes
        RETURNING id
        """,
        (experiment["name"], experiment["hypothesis"], Jsonb(experiment["changes"])),
    ).fetchone()[0]
    run_id = connection.execute(
        """
        INSERT INTO run (experiment_id, seed, epochs_run, dataset_sha256, weights_sha256, device)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON CONFLICT (experiment_id, seed) DO UPDATE SET epochs_run = excluded.epochs_run,
            dataset_sha256 = excluded.dataset_sha256, weights_sha256 = excluded.weights_sha256, device = excluded.device
        RETURNING id
        """,
        (
            experiment_id,
            seed,
            record["epochs_run"],
            record["dataset"]["sha256"],
            record["weights_sha256"],
            record["environment"]["device"],
        ),
    ).fetchone()[0]
    for folder, notes in scores["folders"].items():
        connection.execute(
            """
            INSERT INTO evaluation (run_id, folder, photos_sha256, map50, map50_95) VALUES (%s, %s, %s, %s, %s)
            ON CONFLICT (run_id, folder) DO UPDATE SET photos_sha256 = excluded.photos_sha256,
                map50 = excluded.map50, map50_95 = excluded.map50_95
            """,
            (run_id, folder, notes["photos_sha256"], notes["map50"], notes["map50_95"]),
        )


def load(connection: psycopg.Connection, plan: dict) -> int:
    """Registra todos los entrenamientos del plan. Si uno falla, no guarda ninguno."""
    with connection.transaction():
        for experiment in plan["experiments"]:
            for seed in plan["seeds"]:
                folder = Path("runs") / run_name(experiment["name"], seed)
                try:
                    record = json.loads((folder / "model.json").read_text(encoding="utf-8"))
                    scores = json.loads((folder / "scores.json").read_text(encoding="utf-8"))
                    sha256 = file_hash(folder / "weights/best.pt")
                except FileNotFoundError as error:
                    raise SystemExit(f"No existe {error.filename}: entrena y ejecuta score_runs.py")
                problems = check_run(record, scores, sha256, plan["common"], experiment["changes"], seed)
                if problems:
                    raise SystemExit(f"{folder} no corresponde al plan: {', '.join(problems)}")
                save_run(connection, experiment, seed, record, scores)
    return len(plan["experiments"]) * len(plan["seeds"])


def summarize(connection: psycopg.Connection, folder: str) -> dict[str, dict]:
    """Devuelve {experimento: {"runs", "mean", "low", "high"}} con el mAP50-95 en una carpeta."""
    return {
        name: {"runs": runs, "mean": round(float(mean), 4), "low": float(low), "high": float(high)}
        for name, runs, mean, low, high in connection.execute(SUMMARY, (folder,))
    }


def decide(target: dict[str, dict], guard: dict[str, dict], base: str, min_gain: float) -> str | None:
    """Devuelve el experimento que le gana a la referencia, o None."""
    # TODO 3: una variante gana si cumple las tres condiciones:
    # - en target, su peor semilla ("low") supera la mejor semilla de base ("high")
    # - en target, su media supera la de base en min_gain o más
    # - en guard, su media no baja min_gain o más respecto a la de base
    # Si ganan varias, devuelve la de mayor media en target. Si no gana ninguna, None.
    raise NotImplementedError("TODO 3")


def positive(text: str) -> float:
    value = float(text)
    if not 0 < value < float("inf"):  # también descarta nan
        raise argparse.ArgumentTypeError(f"{text} no es un número mayor que 0")
    return value


def main() -> None:
    parser = argparse.ArgumentParser(description="Registra y resume los experimentos")
    parser.add_argument("--target", default="hard", help="carpeta de fotos en la que quieres mejorar")
    parser.add_argument("--guard", default="v1", help="carpeta en la que no aceptas empeorar")
    parser.add_argument("--min-gain", type=positive, required=True, help="mAP50-95 que debe ganar una variante")
    args = parser.parse_args()

    plan = read_plan()
    base = plan["experiments"][0]["name"]
    with psycopg.connect() as connection:
        print(f"{load(connection, plan)} entrenamientos registrados")
        cursor = connection.execute(ROWS)
        with open("experiments.csv", "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file, lineterminator="\n")
            writer.writerow(column.name for column in cursor.description)
            writer.writerows(cursor)
        target, guard = summarize(connection, args.target), summarize(connection, args.guard)

    winner = decide(target, guard, base, args.min_gain)
    decision = {
        "target": args.target,
        "guard": args.guard,
        "min_gain": args.min_gain,
        "base": base,
        "summary": {args.target: target, args.guard: guard},
        "winner": winner,
        # La primera semilla del plan, no la mejor: elegir la mejor sería elegir la suerte.
        "v2": run_name(winner or base, plan["seeds"][0]),
    }
    Path("decision.json").write_text(json.dumps(decision, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for folder, summary in decision["summary"].items():
        for name, row in summary.items():
            print(f"{folder:<5} {name:<12} media {row['mean']:.3f}  de {row['low']:.3f} a {row['high']:.3f}  ({row['runs']} semillas)")
    print(f"ganador: {winner or 'ninguno'}. v2 sale de runs/{decision['v2']}")


if __name__ == "__main__":
    main()
