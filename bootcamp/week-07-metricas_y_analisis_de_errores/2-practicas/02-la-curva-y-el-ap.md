# Práctica 02 — La curva y el AP

> Vas a calcular el mAP de tu modelo con tu propio código y compararlo con el de Ultralytics.

**Tiempo estimado**: 1 h 15 min

## 🎯 Qué vas a conseguir

- El AP de un ejemplo, calculado en papel
- `predictions.py` y `score.py`, que miden cualquier modelo
- La prueba de que tu cálculo y el oficial coinciden

## 📋 Antes de empezar

Termina la [práctica 01](01-contar-aciertos.md) y lee [La curva y el AP](../1-teoria/03-la-curva-y-el-ap.md).

## Paso 1: El AP en papel

Hay 4 objetos y 6 detecciones, de mayor a menor confianza. Aciertan la 1, la 3 y la 4. Sin mirar la teoría:

1. Escribe la precisión y el recall después de cada detección.
2. Dibuja los puntos: recall en horizontal y precisión en vertical.
3. Quita los dientes y suma el área.

**Verifica**: 0,625.

## Paso 2: Escribir la curva

**Por qué**: con cientos de detecciones el papel no alcanza. Agrega al final de `metrics.py`, con dos líneas en blanco antes:

```python
def pr_curve(scores, correct, total):
    """Precisión y recall después de cada detección, de mayor a menor confianza."""
    order = np.argsort(-np.asarray(scores, dtype=float), kind="stable")
    hits = np.cumsum(np.asarray(correct, dtype=bool)[order])
    return hits / np.arange(1, len(hits) + 1), hits / total


def average_precision(precision, recall):
    """Promedio de la precisión en 101 valores de recall: 0, 0,01, 0,02... 1."""
    # Cada punto toma la mejor precisión que queda a su derecha: así desaparecen los dientes.
    envelope = np.append(np.maximum.accumulate(precision[::-1])[::-1], 0.0)
    return float(envelope[np.searchsorted(recall, np.linspace(0, 1, 101))].mean())


def class_ap(detections, truths, name, min_iou=0.5):
    """AP de una clase en todas las fotos. detections y truths son {foto: lista}."""
    scores, correct, total = [], [], 0
    for photo, objects in truths.items():
        real = [item for item in objects if item[0] == name]
        found = [item for item in detections[photo] if item[0] == name]
        total += len(real)
        scores += [score for _, score, _ in found]
        correct += [index is not None for index in match_photo(found, real, min_iou)]
    if not total:
        raise ValueError(f"no hay ningún objeto real de la clase {name}")
    return average_precision(*pr_curve(scores, correct, total)) if scores else 0.0
```

- `np.cumsum` suma acumulando: `[1, 0, 1]` se convierte en `[1, 1, 2]`. Son los aciertos hasta cada fila.
- `np.maximum.accumulate` hace lo mismo con el máximo. Se aplica a la lista al revés para mirar hacia la derecha.
- `np.searchsorted` busca el primer punto que alcanza cada recall. Los que nunca se alcanzan toman el 0 del final.

## Paso 3: Comprobarla

En `test_metrics.py`, cambia la línea del `import` por estas:

```python
import numpy as np

from metrics import average_precision, class_ap, match_photo, pr_curve, precision_recall
```

Y agrega esto **antes** del `print` final:

```python
# El ejemplo de la teoría 03: cuatro objetos y seis detecciones.
precision, recall = pr_curve([0.9, 0.8, 0.7, 0.6, 0.5, 0.4], [1, 0, 1, 1, 0, 0], 4)
assert np.allclose(precision, [1, 1 / 2, 2 / 3, 3 / 4, 3 / 5, 1 / 2])
assert np.allclose(recall, [0.25, 0.25, 0.5, 0.75, 0.75, 0.75])
assert np.isclose(average_precision(precision, recall), 63.5 / 101)

# Una foto sin objetos también cuenta: ahí todo lo detectado es falso.
photos = {"a": [("taza", (0, 0, 10, 10))], "b": []}
found = {"a": [("taza", 0.5, (0, 0, 10, 10))], "b": [("taza", 0.9, (0, 0, 10, 10))]}
assert np.isclose(class_ap(found, photos, "taza"), 0.5)
```

```bash
cd ~/code/vision
uv run python test_metrics.py
# Todas las pruebas pasaron.
```

`63.5 / 101` es 0,629: el promedio de 101 alturas. Tu 0,625 es el área exacta.

## Paso 4: Leer etiquetas y detecciones

**Por qué**: falta traer los datos reales. Este módulo lee **solo val**: las fotos de test siguen guardadas.

Crea `predictions.py`:

```python
"""Lee las etiquetas de val y las detecciones de un modelo. Los demás programas importan este módulo."""

import cv2
from ultralytics import YOLO

from classifier import read_classes
from detect import find_images
from geometry import yolo_to_xyxy
from yolo_export import parse_line


def val_photos(folder):
    """Fotos de validación de un dataset. Las de test siguen guardadas hasta el final."""
    images = folder / "images" / "val"
    photos = find_images(images) if images.is_dir() else []
    if not photos:
        raise SystemExit(f"No hay fotos en {images}")
    return photos


def read_truths(folder):
    """Devuelve {foto: [(clase, caja en píxeles), ...]}."""
    classes, truths = read_classes(), {}
    for path in val_photos(folder):
        height, width = cv2.imread(str(path)).shape[:2]
        lines = (folder / "labels" / "val" / f"{path.stem}.txt").read_text(encoding="utf-8").splitlines()
        labels = [parse_line(line, classes) for line in lines]
        truths[path.name] = [(name, yolo_to_xyxy(box, width, height)) for name, box in labels]
    return truths


def read_detections(weights, folder):
    """Devuelve {foto: [(clase, confianza, caja en píxeles), ...]} con casi todas las sospechas."""
    model, detections = YOLO(weights), {}
    for path in val_photos(folder):
        # rect=False usa siempre el cuadrado completo, para medir en las mismas condiciones que val.
        result = model.predict(cv2.imread(str(path)), conf=0.001, rect=False, verbose=False)[0]
        detections[path.name] = [
            (result.names[int(box.cls)], float(box.conf), tuple(box.xyxy[0].tolist())) for box in result.boxes
        ]
    return detections
```

`conf=0.001` acepta casi todas las sospechas. Con 0,25 la curva quedaría cortada y el AP sería menor.

## Paso 5: Calcular y comparar

Crea `score.py`:

```python
"""Calcula el AP de un modelo y lo compara con el de Ultralytics.

Uso:
    uv run python score.py models/v1.pt datasets/v1
"""

import sys
from pathlib import Path

import numpy as np
from ultralytics import YOLO

from classifier import read_classes
from metrics import class_ap
from predictions import read_detections, read_truths

if len(sys.argv) != 3:
    raise SystemExit("Uso: score.py PESOS CARPETA_DEL_DATASET")
weights, folder = sys.argv[1], Path(sys.argv[2])
truths, detections = read_truths(folder), read_detections(weights, folder)
levels = np.linspace(0.5, 0.95, 10)
table = np.array([[class_ap(detections, truths, name, level) for level in levels] for name in read_classes()])

official = YOLO(weights).val(
    data=str(folder / "data.yaml"), rect=False, workers=0, plots=False, verbose=False,
    project=str(Path("output/val").resolve()), name="score", exist_ok=True,
).box
print(f"{'clase':<16} {'AP50':>6} {'AP50-95':>8}")
for name, row in zip(read_classes(), table):
    print(f"{name:<16} {row[0]:>6.3f} {row.mean():>8.3f}")
print(f"{'mAP (tuyo)':<16} {table[:, 0].mean():>6.3f} {table.mean():>8.3f}")
print(f"{'mAP Ultralytics':<16} {official.map50:>6.3f} {official.map:>8.3f}")
```

```bash
cd ~/code/vision
uv run python score.py models/v1.pt datasets/v1 | tail -n 6
```

`tail -n 6` deja solo las últimas seis líneas. En el proyecto de prueba, hecho con dibujos:

```text
clase              AP50  AP50-95
cinta métrica     1.000    0.901
cuaderno          1.000    1.000
taza              1.000    0.969
mAP (tuyo)        1.000    0.957
mAP Ultralytics   1.000    0.957
```

**Tus números serán más bajos.** Los dibujos son casi todos iguales; las fotos reales, no.

**Verifica**: tus dos últimas filas se parecen. En las pruebas, la diferencia no pasó de 0,03. Cuando existe, tiene dos causas:

- `val` permite que una misma caja proponga varias clases; `predict` se queda con la mejor.
- `val` usa NMS con IoU de 0,7 y `predict`, de 0,5.

Tu programa mide lo que hace `detect.py`, que es lo que verá quien use tu sistema.

## Paso 6: Mirar la curva oficial

```bash
cd ~/code/vision
explorer.exe runs\\v1         # Windows con WSL2
xdg-open runs/v1             # Linux con escritorio
```

Abre `BoxPR_curve.svg` con el navegador. Hay una línea por clase. Busca la clase cuya línea cae antes: es la de menor AP50 en
tu tabla.

## Paso 7: Guardar tu trabajo

```bash
cd ~/code/vision
git add metrics.py test_metrics.py predictions.py score.py
git commit -m "feat: compute average precision"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Calculé un AP en papel y el programa lo confirma
- [ ] Mi mAP50 queda a menos de 0,05 del oficial
- [ ] Sé cuál es mi clase más difícil

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `no hay ningún objeto real de la clase...` | Val no tiene esa clase | Construye el dataset con otra semilla, como en la semana 05 |
| `No hay fotos en ...` | La ruta no es la carpeta del dataset | Usa `datasets/v1`, sin `images` |
| La diferencia pasa de 0,05 | Val es muy pequeño, o cambiaste `conf` | Revisa `conf=0.001`. Con menos de 10 objetos por clase, anótalo |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 01 — Contar aciertos](01-contar-aciertos.md) | [Práctica 03 — Fotos difíciles](03-fotos-dificiles.md) |
