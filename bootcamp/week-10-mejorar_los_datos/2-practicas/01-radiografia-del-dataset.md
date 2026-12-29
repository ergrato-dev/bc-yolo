# Práctica 01 — Radiografía del dataset

> Antes de tomar una sola foto, averigua cuáles te faltan.

**Tiempo estimado**: 1 h, más el tiempo de tomar las fotos

## 🎯 Qué vas a conseguir

- `audit.py`, que cuenta y mide las cajas como las ve la red
- Tres sesiones nuevas de fotos que atacan un error tuyo

## 📋 Antes de empezar

- Lee [Qué le falta al dataset](../1-teoria/01-que-le-falta-al-dataset.md)
- Ten `datasets/v1`, `metrics_v2.json` y `metrics_v2_hard.json`
- Conserva las sesiones anteriores en `photos/raw`: `clean_photos.py` vuelve a crear `photos/clean` desde ahí

## Paso 1: Contar y medir

**Por qué**: abrir carpetas y mirar da una impresión. Contar da una respuesta.

Crea `audit.py`:

```python
"""Radiografía de un dataset: cuántas cajas hay por clase y qué tamaño ven en la red.

Uso:
    uv run python audit.py v1 --imgsz 640
"""

import argparse
from statistics import median

import cv2

from classifier import read_classes
from dataset import DATASETS_DIR, SPLITS
from detect import find_images
from yolo_export import parse_line

SMALL = 32 * 32  # área en píxeles por debajo de la cual COCO llama pequeño a un objeto


def seen_size(box, width, height, imgsz):
    """Ancho y alto de una caja YOLO, en píxeles, después de reducir la foto a imgsz."""
    scale = imgsz / max(width, height)
    return box[2] * width * scale, box[3] * height * scale


def audit(version, split, imgsz):
    """Devuelve ({clase: [(ancho, alto), ...]}, fotos, fotos sin objetos)."""
    classes, folder = read_classes(), DATASETS_DIR / version
    sizes, photos = {name: [] for name in classes}, find_images(folder / "images" / split)
    empty = 0
    for path in photos:
        height, width = cv2.imread(str(path)).shape[:2]
        lines = (folder / "labels" / split / f"{path.stem}.txt").read_text(encoding="utf-8").splitlines()
        empty += not lines
        for name, box in (parse_line(line, classes) for line in lines):
            sizes[name].append(seen_size(box, width, height, imgsz))
    return sizes, len(photos), empty


def main():
    parser = argparse.ArgumentParser(description="Cuenta y mide las cajas de un dataset")
    parser.add_argument("version", help="v1, v2...")
    parser.add_argument("--imgsz", type=int, default=640, help="entrada con la que entrenas")
    args = parser.parse_args()
    for split in SPLITS[:2]:  # test sigue cerrado hasta la semana 16
        sizes, photos, empty = audit(args.version, split, args.imgsz)
        total = sum(len(rows) for rows in sizes.values())
        print(f"{split}: {photos} fotos, {empty} sin objetos, {total} cajas")
        for name, rows in sizes.items():
            small = sum(w * h < SMALL for w, h in rows)
            side = median(min(row) for row in rows) if rows else 0
            share = len(rows) / total if total else 0
            print(f"  {name:<16} {len(rows):>4} cajas {share:>4.0%}  lado menor {side:>4.0f} px  pequeñas {small}")


if __name__ == "__main__":
    main()
```

`seen_size` hace la cuenta de la teoría 02: primero pasa la caja a píxeles de la foto y luego la reduce a la entrada de la red.

Ejecútalo con el `imgsz` de tu `experiments.toml`:

```bash
cd ~/code/vision
uv run python audit.py v1 --imgsz 320
# train: 50 fotos, 5 sin objetos, 92 cajas
#   cinta métrica      27 cajas  29%  lado menor   30 px  pequeñas 4
#   cuaderno           32 cajas  35%  lado menor   56 px  pequeñas 0
#   taza               33 cajas  36%  lado menor   60 px  pequeñas 0
# val: 20 fotos, 2 sin objetos, 37 cajas
# ...
```

En la prueba no hay desbalance de clases. Hay otra cosa: la cinta es la más angosta y la única con cajas pequeñas.

**Verifica** que las cajas de train sumen lo mismo que `boxes` en `dataset_v1.json`.

## Paso 2: Cruzarlo con los errores

**Por qué**: un desbalance que no produce errores no merece tu tiempo.

```bash
cd ~/code/vision
uv run python -c "
import json
from collections import Counter
for name in ('v2', 'v2_hard'):
    report = json.load(open(f'metrics_{name}.json'))
    print(name, {key: row['ap50_95'] for key, row in report['classes'].items()})
    print('  ', dict(Counter((e['kind'], e['class']) for e in report['errors'])))
"
```

Sale una línea con el AP de cada clase y otra con los errores de cada tipo. Abre las fotos de `output/errors/v2_hard` y busca qué tienen en
común: ¿luz?, ¿distancia?, ¿un fondo?, ¿una clase?

Copia el informe de la semana y escribe ahí tu diagnóstico, antes de tomar fotos:

```bash
cd ~/code/vision
cp ~/code/bc-yolo/bootcamp/week-10-mejorar_los_datos/3-proyecto/starter/data_report.md .
```

Completa la parte "El diagnóstico".

## Paso 3: Tomar las fotos

Toma **tres sesiones nuevas de 10 fotos o más**, en la condición que falla. Vas a etiquetar solo la mitad: las demás sirven para poder elegir.

- Cada sesión, en un lugar o momento que **no** esté en `dataset_v1.json`. Si repites `cocina_noche`, y esa sesión está en val, estarías
  entrenando con lo mismo que usas para medir.
- Incluye en cada sesión una o dos fotos sin ningún objeto.
- Valen las reglas de la semana 05: sin personas, sin documentos y sin pantallas.

Guárdalas en `photos/raw`, una carpeta por sesión, y límpialas:

```bash
cd ~/code/vision
uv run python clean_photos.py
# bodega_noche: 10 fotos
# cocina_dia: 10 fotos
# ...
# total: 110 fotos en photos/clean
```

**Verifica** que el total sea el de antes más las nuevas. Si es menor, falta alguna sesión vieja en `photos/raw`. Tu dataset v1 no corre
peligro: vive en `datasets/v1`.

## Paso 4: Guardar

```bash
cd ~/code/vision
git add audit.py data_report.md
git commit -m "feat: audit the dataset before collecting photos"
```

## ✅ Resultado

- [ ] Sé qué clase tiene menos cajas y cuál llega más pequeña a la red
- [ ] Escribí qué error quiero corregir antes de tomar fotos
- [ ] Tengo tres sesiones nuevas en `photos/clean`

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `FileNotFoundError: datasets/...` | La versión no existe | Escribe `v1`, sin la ruta |
| `repetida, no se copia` | Copiaste la misma foto en dos sesiones | Está bien: se conserva una |
| `Cambia el nombre de` una carpeta | Tiene mayúsculas, tildes o espacios | Usa minúsculas, números y `_` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Versiones y comparaciones justas](../1-teoria/05-versiones-y-comparaciones-justas.md) | [Práctica 02 — Detectar por recortes](02-detectar-por-recortes.md) |
