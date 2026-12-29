# Práctica 02 — Detectar por recortes

> El mismo modelo pasa de 8 aciertos a 37 sin entrenar nada. Solo cambia cómo le das la foto.

**Tiempo estimado**: 1 h

## 🎯 Qué vas a conseguir

- `tiles.py`, que detecta por recortes y une los resultados
- Una medida de cuánto ganas y cuánto tiempo te cuesta

## 📋 Antes de empezar

- Lee [Objetos pequeños](../1-teoria/02-objetos-pequenos.md)
- Ten `models/v2.pt` y `boxes.py`, de la semana 04

## Paso 1: Fabricar una vista lejana

**Por qué**: para medir necesitas objetos pequeños con sus etiquetas. Pegando 16 fotos de val en una, los objetos se ven
cuatro veces más pequeños y las etiquetas se calculan solas.

Crea `make_far.py`:

```python
"""Crea datasets/far: las fotos de val pegadas de 16 en 16, como una vista desde lejos."""

import shutil
from pathlib import Path

import cv2
import numpy as np

from predictions import val_photos

SOURCE, TARGET = Path("datasets/v1"), Path("datasets/far")
SIDE, CELL_W, CELL_H = 4, 800, 600

shutil.rmtree(TARGET, ignore_errors=True)
for name in ("images", "labels"):
    (TARGET / name / "val").mkdir(parents=True)

photos = val_photos(SOURCE)
for number, start in enumerate(range(0, len(photos), SIDE * SIDE), start=1):
    canvas = np.full((SIDE * CELL_H, SIDE * CELL_W, 3), 114, dtype=np.uint8)
    lines = []
    for position, path in enumerate(photos[start : start + SIDE * SIDE]):
        row, column = divmod(position, SIDE)
        cell = cv2.resize(cv2.imread(str(path)), (CELL_W, CELL_H), interpolation=cv2.INTER_AREA)
        canvas[row * CELL_H : (row + 1) * CELL_H, column * CELL_W : (column + 1) * CELL_W] = cell
        for line in (SOURCE / "labels" / "val" / f"{path.stem}.txt").read_text(encoding="utf-8").splitlines():
            label, *box = line.split()
            cx, cy, w, h = map(float, box)
            lines.append(f"{label} {(column + cx) / SIDE:.6f} {(row + cy) / SIDE:.6f} {w / SIDE:.6f} {h / SIDE:.6f}\n")
    cv2.imwrite(str(TARGET / "images" / "val" / f"far_{number}.jpg"), canvas)
    (TARGET / "labels" / "val" / f"far_{number}.txt").write_text("".join(lines), encoding="utf-8")
    print(f"far_{number}.jpg: {len(lines)} objetos")
```

```bash
cd ~/code/vision
uv run python make_far.py
# far_1.jpg: 30 objetos
# far_2.jpg: 7 objetos
```

Abre `datasets/far/images/val/far_1.jpg`. Mide 3200 × 2400.

**Verifica** que los objetos sumen lo mismo que tienes en val. Es la misma cuenta de caja que hiciste con el mosaico de la semana 09.

## Paso 2: Escribir los recortes

Crea `tiles.py`:

```python
"""Detecta por recortes: parte la foto, busca en cada trozo y une los resultados.

Uso:
    uv run python tiles.py models/v2.pt datasets/far --size 1000 --overlap 300 --conf 0.5
"""

import argparse
import time
from pathlib import Path

import cv2
from ultralytics import YOLO

from boxes import nms_by_class
from predictions import read_truths, val_photos
from thresholds import count_at


def starts(length, size, overlap):
    """Dónde empieza cada recorte a lo largo de un lado. El último termina justo en el borde."""
    if length <= size:
        return [0]
    return [*range(0, length - size, size - overlap), length - size]


def windows(width, height, size, overlap):
    """Recortes (x1, y1, x2, y2) que cubren toda la foto."""
    return [
        (x, y, min(x + size, width), min(y + size, height))
        for y in starts(height, size, overlap)
        for x in starts(width, size, overlap)
    ]


def is_cut(box, window, width, height, margin=3):
    """Dice si la caja toca un borde del recorte que no es borde de la foto: el objeto sigue al otro lado."""
    x1, y1, x2, y2 = window
    return (
        (x1 > 0 and box[0] < x1 + margin)
        or (y1 > 0 and box[1] < y1 + margin)
        or (x2 < width and box[2] > x2 - margin)
        or (y2 < height and box[3] > y2 - margin)
    )


def find(model, image, conf):
    """Detecciones (clase, confianza, caja) de una imagen."""
    result = model.predict(image, conf=conf, rect=False, verbose=False)[0]
    return [(result.names[int(box.cls)], float(box.conf), tuple(box.xyxy[0].tolist())) for box in result.boxes]


def find_in_tiles(model, image, conf, size, overlap):
    """Detecciones de todos los recortes, en coordenadas de la foto y sin repetidas."""
    height, width = image.shape[:2]
    found = []
    for window in windows(width, height, size, overlap):
        x1, y1, x2, y2 = window
        for name, score, box in find(model, image[y1:y2, x1:x2], conf):
            moved = (box[0] + x1, box[1] + y1, box[2] + x1, box[3] + y1)
            if not is_cut(moved, window, width, height):
                found.append((name, score, moved))
    if not found:
        return []
    names, scores, boxes = zip(*found)
    return [found[i] for i in nms_by_class(boxes, scores, names)]


def main():
    parser = argparse.ArgumentParser(description="Compara la foto completa con los recortes")
    parser.add_argument("weights", type=Path)
    parser.add_argument("folder", type=Path, help="carpeta del dataset")
    parser.add_argument("--size", type=int, default=1000, help="lado del recorte en píxeles")
    parser.add_argument("--overlap", type=int, default=300, help="píxeles que comparten dos recortes vecinos")
    parser.add_argument("--conf", type=float, default=0.5)
    args = parser.parse_args()
    if not 0 <= args.overlap < args.size:
        raise SystemExit("--overlap debe ser menor que --size")

    truths, model = read_truths(args.folder), YOLO(args.weights)
    images = {path.name: cv2.imread(str(path)) for path in val_photos(args.folder)}
    model.predict(next(iter(images.values())), verbose=False)  # la primera inferencia siempre tarda más
    for title, search in (
        ("completa", lambda image: find(model, image, args.conf)),
        ("recortes", lambda image: find_in_tiles(model, image, args.conf, args.size, args.overlap)),
    ):
        begin = time.perf_counter()
        detections = {name: search(image) for name, image in images.items()}
        spent = (time.perf_counter() - begin) / len(images) * 1000
        hits, false, missed = count_at(detections, truths, args.conf)
        print(f"{title}  aciertos {hits:>3}  falsos {false:>3}  omitidos {missed:>3}  {spent:>5.0f} ms por foto")


if __name__ == "__main__":
    main()
```

- `starts` avanza `size - overlap` píxeles cada vez y agrega un último recorte pegado al borde, para no dejar una franja sin mirar.
- `is_cut` detecta los pedazos. `margin` existe porque la caja que predice la red casi nunca toca el borde exacto.
- `find_in_tiles` suma la esquina del recorte a cada caja y termina con el NMS por clase que escribiste en la semana 04.

## Paso 3: Probarlo con cuentas a mano

**Por qué**: un error de una resta aquí deja franjas de la foto sin mirar, y nada te avisa.

Crea `test_tiles.py`:

```python
"""Comprueba los recortes con cuentas hechas a mano."""

from tiles import is_cut, starts, windows

assert starts(800, 1000, 300) == [0]
assert starts(1000, 1000, 300) == [0]
assert starts(2400, 1000, 300) == [0, 700, 1400]
assert starts(2500, 1000, 300) == [0, 700, 1400, 1500]

found = windows(3200, 2400, 1000, 300)
assert len(found) == 15 and found[-1] == (2200, 1400, 3200, 2400)
assert windows(800, 600, 1000, 300) == [(0, 0, 800, 600)]

window = (700, 0, 1700, 1000)
assert is_cut((700, 100, 900, 200), window, 3200, 2400)  # sigue a la izquierda
assert is_cut((900, 800, 990, 999), window, 3200, 2400)  # sigue abajo
assert not is_cut((900, 0, 990, 200), window, 3200, 2400)  # toca el borde real de la foto
assert not is_cut((900, 100, 990, 200), window, 3200, 2400)
print("recortes: todo bien")
```

```bash
cd ~/code/vision
uv run python test_tiles.py
# recortes: todo bien
```

Haz en papel el tercer `assert`: con 2400 píxeles, recortes de 1000 y solape de 300, ¿por qué empiezan en 0, 700 y 1400?

## Paso 4: Medir

```bash
cd ~/code/vision
uv run python tiles.py models/v2.pt datasets/far
# completa  aciertos   8  falsos   0  omitidos  29     44 ms por foto
# recortes  aciertos  37  falsos   0  omitidos   0    262 ms por foto
uv run python tiles.py models/v2.pt datasets/far --overlap 0
# completa  aciertos   8  falsos   0  omitidos  29     36 ms por foto
# recortes  aciertos  32  falsos   0  omitidos   5    196 ms por foto
```

Son los resultados de la prueba, en CPU y con entrada de 320. Con entrada de 640, tu foto completa sale mejor.

Sin solape se pierden cinco objetos: quedaron partidos entre dos recortes y `is_cut` descartó los dos pedazos.

**Ahora con fotos normales:**

```bash
cd ~/code/vision
uv run python tiles.py models/v2.pt datasets/v1
# completa  aciertos  37  falsos   0  omitidos   0     24 ms por foto
# recortes  aciertos  33  falsos   0  omitidos   4     68 ms por foto
```

Empeora. Aquí hay objetos más grandes que el solape de 300 píxeles, y no caben enteros en ningún recorte.

**Verifica** la regla: sube `--size` y `--overlap` hasta que tus objetos quepan, y mira si recuperas los aciertos.

## Paso 5: Guardar

```bash
cd ~/code/vision
git add make_far.py tiles.py test_tiles.py
git commit -m "feat: detect small objects with tiles"
```

Anota en `data_report.md`, en "Objetos pequeños", tus dos medidas y si tu dominio necesita recortes.

## ✅ Resultado

- [ ] `test_tiles.py` pasa y puedo explicar cada posición
- [ ] Medí las dos formas en `far` y en `v1`
- [ ] Sé cuántas veces más tarda

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `No hay fotos en datasets/far/images/val` | Falta el paso 1 | Ejecuta `make_far.py` |
| Muchos falsos con recortes | El fondo ampliado confunde al modelo | Sube `--conf`, o entrena con fotos de cerca |
| `--overlap debe ser menor que --size` | El recorte no avanzaría nunca | Baja el solape |
| Se queda sin memoria | Fotos enormes, todas cargadas a la vez | Prueba con menos fotos |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 01 — Radiografía del dataset](01-radiografia-del-dataset.md) | [Práctica 03 — Buscar con palabras](03-buscar-con-palabras.md) |
