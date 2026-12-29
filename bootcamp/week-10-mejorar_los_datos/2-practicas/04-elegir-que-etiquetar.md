# Práctica 04 — Elegir qué etiquetar

> Tu modelo ordena las fotos nuevas de la que más duda a la que menos. Tú etiquetas solo la mitad.

**Tiempo estimado**: 30 min

## 🎯 Qué vas a conseguir

- `select_photos.py`, que elige las fotos por duda, con tope por sesión y una parte al azar
- `selection.json`, el registro de qué elegiste y por qué
- El plan del experimento, escrito antes de etiquetar

## 📋 Antes de empezar

- Lee [Active learning](../1-teoria/04-active-learning.md) y [Versiones y comparaciones justas](../1-teoria/05-versiones-y-comparaciones-justas.md)
- Ten las tres sesiones nuevas de la práctica 01 en `photos/clean`

## Paso 1: El programa que elige

Crea `select_photos.py`:

```python
"""Elige qué fotos nuevas vale la pena etiquetar.

Uso:
    uv run python select_photos.py --model models/v2.pt --count 15

Mira las fotos de photos/clean cuya sesión no está en el dataset. Copia las
elegidas en photos/to_label y deja selection.json, que va a git.
"""

import argparse
import json
import random
import shutil
from collections import Counter
from pathlib import Path

import cv2
from ultralytics import YOLO

from dataset import CLEAN_DIR
from detect import find_images
from train import file_hash

TARGET = Path("photos/to_label")
FLOOR = 0.1  # por debajo, una sospecha no cuenta como detección


def doubt(scores):
    """Duda de una foto, de 0 a 1. Vale 1 si alguna confianza es 0,5 o si el modelo no ve nada."""
    kept = [score for score in scores if score >= FLOOR]
    return max((1 - abs(2 * score - 1) for score in kept), default=1.0)


def session(name):
    return name.split("__", 1)[0]


def pick(doubts, count, per_session, explore, seed):
    """Devuelve {foto: motivo}. Primero las más dudosas, con un tope por sesión; el resto, al azar."""
    chosen, used = {}, Counter()
    for name in sorted(doubts, key=lambda name: (-doubts[name], name)):
        if len(chosen) < count - explore and used[session(name)] < per_session:
            chosen[name] = "duda"
            used[session(name)] += 1
    rest = sorted(set(doubts) - set(chosen))
    for name in random.Random(seed).sample(rest, min(count - len(chosen), len(rest))):
        chosen[name] = "azar"
    return chosen


def main():
    parser = argparse.ArgumentParser(description="Elige fotos para etiquetar")
    parser.add_argument("--model", type=Path, default=Path("models/v2.pt"))
    parser.add_argument("--base", default="v1", help="dataset que ya tienes")
    parser.add_argument("--count", type=int, default=15, help="fotos que vas a etiquetar")
    parser.add_argument("--per-session", type=int, default=5, help="máximo de dudosas por sesión")
    parser.add_argument("--explore", type=int, default=3, help="cuántas se eligen al azar")
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    known = json.loads(Path(f"dataset_{args.base}.json").read_text(encoding="utf-8"))["sessions"]
    photos = [path for path in find_images(CLEAN_DIR) if session(path.name) not in known]
    if len(photos) < args.count:
        raise SystemExit(f"Hay {len(photos)} fotos nuevas y pides {args.count}: toma más y ejecuta clean_photos.py")

    model, doubts = YOLO(args.model), {}
    for path in photos:
        result = model.predict(cv2.imread(str(path)), conf=0.001, rect=False, verbose=False)[0]
        doubts[path.name] = round(doubt(result.boxes.conf.tolist()), 4)
    chosen = pick(doubts, args.count, args.per_session, args.explore, args.seed)

    shutil.rmtree(TARGET, ignore_errors=True)
    TARGET.mkdir(parents=True)
    for name in chosen:
        shutil.copyfile(CLEAN_DIR / name, TARGET / name)
        print(f"{name:<28} duda {doubts[name]:.2f}  {chosen[name]}")
    report = {
        "model_sha256": file_hash(args.model),
        "pool": len(photos),
        "seed": args.seed,
        "photos": {name: {"doubt": doubts[name], "reason": reason} for name, reason in sorted(chosen.items())},
    }
    Path("selection.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(chosen)} de {len(photos)} fotos nuevas en {TARGET}")


if __name__ == "__main__":
    main()
```

- El programa solo mira fotos cuya sesión **no** está en `dataset_v1.json`. Las de val y test quedan fuera desde el principio.
- `sorted` con `(-duda, nombre)` ordena de mayor a menor duda y resuelve los empates por nombre: la misma entrada da la misma selección.
- `random.Random(seed).sample` elige sin repetir.

## Paso 2: Probarlo sin fotos

```bash
cd ~/code/vision
uv run python -c "
from select_photos import doubt, pick
print([round(doubt([c]), 2) for c in (0.95, 0.8, 0.5, 0.2, 0.05)], doubt([]))
doubts = {'a__1.jpg': 0.9, 'a__2.jpg': 0.8, 'a__3.jpg': 0.7, 'b__1.jpg': 0.2, 'b__2.jpg': 0.1}
print(pick(doubts, count=4, per_session=2, explore=1, seed=0))
"
# [0.1, 0.4, 1.0, 0.4, 1.0] 1.0
# {'a__1.jpg': 'duda', 'a__2.jpg': 'duda', 'b__1.jpg': 'duda', 'b__2.jpg': 'azar'}
```

`a__3.jpg` es la tercera más dudosa y no entra por duda: la sesión `a` ya llegó a su tope de 2.

## Paso 3: Elegir

```bash
cd ~/code/vision
uv run python select_photos.py --model models/v2.pt --count 15
# bodega_noche__10.jpg         duda 1.00  duda
# pasillo_noche__10.jpg        duda 1.00  duda
# patio_tarde__10.jpg          duda 1.00  duda
# bodega_noche__09.jpg         duda 0.93  duda
# ...
# bodega_noche__03.jpg         duda 0.11  azar
# 15 de 30 fotos nuevas en photos/to_label
```

Abre `photos/to_label`. En la prueba, las tres primeras son fotos sin objetos: el modelo no vio nada y no puede saber si se le escapó algo.

**Verifica** que haya fotos de las tres sesiones y que entiendas por qué el modelo duda en al menos dos.

No cambies la selección a mano. Si una foto no se puede etiquetar, por ejemplo porque aparece una persona, bórrala de `photos/raw` y repite
desde `clean_photos.py`.

## Paso 4: Escribir el plan

**Por qué ahora**: todavía no hay ninguna nota que te tiente.

Crea `experiments_data.toml`. Copia `seeds` y `[common]` de tu `experiments.toml`, **sin cambiar nada**:

```toml
# Se escribe antes de entrenar. La única diferencia entre los dos experimentos es el dataset.
seeds = [0, 1, 2]

[common]
base = "models/yolo26n.pt"
data = "v1"
epochs = 50
imgsz = 320
batch = 16
patience = 30

[[experiments]]
name = "base"
hypothesis = "Referencia con las opciones de v1"
changes = {}

[[experiments]]
name = "data_v2"
hypothesis = "Quince fotos nuevas, casi todas con poca luz, suben la nota en hard"
changes = { data = "v2" }
```

Con las mismas semillas y opciones, los entrenamientos de `base` son los de la semana 09 y no se repiten.

Completa en `data_report.md` la ganancia mínima que pides y guarda todo:

```bash
cd ~/code/vision
git add select_photos.py selection.json experiments_data.toml data_report.md
git commit -m "feat: select photos and plan the dataset v2 experiment"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] `photos/to_label` tiene las fotos que pedí
- [ ] Explico por qué salió elegida la primera
- [ ] El plan y la ganancia mínima están en git antes de etiquetar

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `Hay 0 fotos nuevas` | Las sesiones nuevas tienen nombres de v1, o falta `clean_photos.py` | Cambia el nombre de las carpetas y límpialas |
| Todas las dudas valen 1 | El modelo no ve nada en esas fotos | Mira si los objetos se reconocen. Si sí, son justo las que necesitas |
| Todas salen de una sesión | `--per-session` es muy alto | Bájalo |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 03 — Buscar con palabras](03-buscar-con-palabras.md) | [Proyecto — Un dataset v2 con mejora medida](../3-proyecto/README.md) |
