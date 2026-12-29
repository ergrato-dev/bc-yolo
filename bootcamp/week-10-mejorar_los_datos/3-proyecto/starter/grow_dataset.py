"""Crea una versión nueva del dataset: la anterior más las fotos elegidas, que van todas a train.

Uso:
    uv run python grow_dataset.py photos/export/v2 --base v1 --version v2

Lee selection.json. Deja datasets/v2 y dataset_v2.json. Val y test no cambian.
"""

import argparse
import hashlib
import json
import shutil
from collections import Counter
from pathlib import Path

from dataset import CLEAN_DIR, DATASETS_DIR, SPLITS, find_problems, fingerprint, to_label_text, version_name
from detect import find_images
from select_photos import session
from train import load_dataset
from yolo_export import read_export


def find_leaks(names: list[str], sessions: dict[str, str]) -> list[str]:
    """Devuelve las fotos cuya sesión ya está en val o en test. sessions es {sesión: parte}."""
    # TODO 1: una sesión que no está en sessions es nueva y no es un problema.
    # Usa session(name), que devuelve lo que va antes de "__".
    raise NotImplementedError("TODO 1")


def file_hashes(folder: Path) -> dict[str, str]:
    """Huella de cada foto y etiqueta de val y test: {"images/val/a.jpg": huella}."""
    return {
        path.relative_to(folder).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for split in ("val", "test")
        for path in sorted(folder.glob(f"*/{split}/*.*"))
    }


def changed_files(before: dict[str, str], after: dict[str, str]) -> list[str]:
    """Devuelve, en orden, los archivos que cambiaron, sobran o faltan entre dos diccionarios de huellas."""
    # TODO 2: recorre los nombres de los dos diccionarios. Un nombre que solo está en uno
    # también es un cambio.
    raise NotImplementedError("TODO 2")


def class_shares(boxes: dict[str, int]) -> dict[str, float]:
    """Convierte {clase: cajas} en {clase: parte del total}, con 2 decimales. Sin cajas, todo vale 0."""
    # TODO 3: divide cada cantidad entre la suma de todas. Cuida la división entre cero.
    raise NotImplementedError("TODO 3")


def grow(export: Path, base: str, version: str) -> None:
    summary = load_dataset(base)
    classes, labels = summary["classes"], read_export(export)
    selected = list(json.loads(Path("selection.json").read_text(encoding="utf-8"))["photos"])
    problems = find_problems(labels, selected, classes)
    problems += [f"{name}: su sesión ya está en val o test" for name in find_leaks(selected, summary["sessions"])]
    if problems:
        raise SystemExit("\n".join(problems))

    source, folder = DATASETS_DIR / base, DATASETS_DIR / version
    shutil.rmtree(folder, ignore_errors=True)
    shutil.copytree(source, folder)
    for name in selected:
        shutil.copyfile(CLEAN_DIR / name, folder / "images/train" / name)
        target = folder / "labels/train" / Path(name).with_suffix(".txt")
        target.write_text(to_label_text(labels[name], classes), encoding="utf-8")
    changed = changed_files(file_hashes(source), file_hashes(folder))
    if changed:
        raise SystemExit("val o test cambiaron:\n" + "\n".join(changed))

    added = Counter(class_name for name in selected for class_name, _ in labels[name])
    before = summary["boxes"]["train"]
    after = {name: before[name] + added[name] for name in classes}
    result = summary | {
        "version": version,
        "base": {"version": base, "sha256": summary["sha256"]},
        "added": sorted(selected),
        "sessions": dict(sorted((summary["sessions"] | {session(name): "train" for name in selected}).items())),
        "photos": {split: len(find_images(folder / "images" / split)) for split in SPLITS},
        "boxes": summary["boxes"] | {"train": after},
        "sha256": fingerprint(folder),
    }
    Path(f"dataset_{version}.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    old, new = class_shares(before), class_shares(after)
    print(f"train: de {summary['photos']['train']} a {result['photos']['train']} fotos")
    for name in classes:
        print(f"  {name:<16} de {before[name]:>3} cajas ({old[name]:.0%}) a {after[name]:>3} ({new[name]:.0%})")
    print(f"val y test: iguales a {base}")
    print(f"huella: {result['sha256'][:12]}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Agrega fotos etiquetadas a train")
    parser.add_argument("export", type=Path, help="carpeta con la exportación descomprimida")
    parser.add_argument("--base", type=version_name, default="v1", help="versión de partida")
    parser.add_argument("--version", type=version_name, default="v2", help="versión nueva")
    args = parser.parse_args()
    if args.base == args.version:
        raise SystemExit("--version debe ser distinta de --base: una versión publicada no se modifica")
    grow(args.export, args.base, args.version)


if __name__ == "__main__":
    main()
