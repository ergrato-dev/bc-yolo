# Práctica 03 — La salida del detector

> Hasta hoy `predict` te entregaba cinco cajas limpias. Vas a ver lo que había antes.

**Tiempo estimado**: 1 h

## 🎯 Qué vas a conseguir

- El módulo `raw_output.py`, que entrega las cajas sin limpiar
- Una imagen con todas las repetidas
- La prueba de que NMS está dentro de `predict`

## 📋 Antes de empezar

Termina la [práctica 02](02-una-cnn.md) y lee
[De clasificar a detectar](../1-teoria/03-de-clasificar-a-detectar.md).

## Paso 1: Sacar la red de su envoltorio

**Por qué**: `YOLO(...)` es un envoltorio cómodo. La red de PyTorch está en su atributo `model` y se usa como
la tuya. Crea `raw_output.py`:

```python
"""La salida del detector antes de limpiar. El proyecto importa este módulo."""

import cv2
import numpy as np
import torch
from ultralytics import YOLO

from geometry import letterbox

MODEL_PATH = "models/yolo26n.pt"


def load_network():
    """Devuelve la red de PyTorch que hay dentro de YOLO y los nombres de las clases."""
    yolo = YOLO(MODEL_PATH)
    return yolo.model.eval(), yolo.names


@torch.no_grad()
def raw_tensor(network, image):
    """Pasa la foto por la red. Devuelve (84, 8400), la escala y el margen."""
    canvas, scale, margin = letterbox(image, 640)
    rgb = cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB)
    batch = torch.from_numpy(rgb).permute(2, 0, 1).float()[None] / 255
    return network(batch)[0][0], scale, margin


def raw_predictions(network, image, conf=0.25):
    """Devuelve cajas xyxy en píxeles de la foto, confianzas y clases, con repetidas."""
    output, scale, (left, top) = raw_tensor(network, image)
    table = output.T.numpy()
    scores, classes = table[:, 4:].max(axis=1), table[:, 4:].argmax(axis=1)
    keep = scores >= conf
    cx, cy, w, h = table[keep, :4].T
    boxes = np.stack([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], axis=1)
    boxes = (boxes - [left, top, left, top]) / scale
    return boxes, scores[keep], classes[keep]
```

- La red devuelve varias cosas. `[0]` toma las predicciones y el segundo `[0]`, la primera foto del lote.
- `.T` cambia filas por columnas: queda una fila por casilla.
- `table[:, 4:]` son las 80 confianzas. `max` da la mayor y `argmax`, de qué clase es.
- `keep` es una lista de verdadero o falso. `table[keep]` conserva solo las filas verdaderas.
- Las tres últimas líneas de cuentas pasan de centro a esquinas y deshacen el letterbox.

## Paso 2: Contar las propuestas

Crea `explore_raw.py`:

```python
from collections import Counter

import cv2

from raw_output import load_network, raw_predictions, raw_tensor

network, names = load_network()
image = cv2.imread("photos/bus.jpg")
output, _, _ = raw_tensor(network, image)
print("salida:", tuple(output.shape))
print("casillas:", " + ".join(f"{640 // s} x {640 // s}" for s in (8, 16, 32)), "=", sum((640 // s) ** 2 for s in (8, 16, 32)))

for conf in (0.0, 0.05, 0.25, 0.5):
    boxes, _, _ = raw_predictions(network, image, conf)
    print(f"confianza >= {conf:<4}  cajas: {len(boxes)}")

boxes, scores, classes = raw_predictions(network, image, 0.25)
print("con 0.25:", dict(Counter(names[int(label)] for label in classes)))
for box in boxes:
    x1, y1, x2, y2 = (round(value) for value in box)
    cv2.rectangle(image, (x1, y1), (x2, y2), (255, 166, 88), 2)
cv2.imwrite("output/raw_boxes.png", image)
```

```bash
cd ~/code/vision
uv run python explore_raw.py
# salida: (84, 8400)
# casillas: 80 x 80 + 40 x 40 + 20 x 20 = 8400
# confianza >= 0.0   cajas: 8400
# confianza >= 0.05  cajas: 60
# confianza >= 0.25  cajas: 48
# confianza >= 0.5   cajas: 40
# con 0.25: {'person': 38, 'bus': 10}
```

**Verifica**: abre `output/raw_boxes.png`. Hay 4 personas y 1 bus, pero 48 cajas. Los bordes se ven gruesos
porque son muchas cajas casi iguales.

Fíjate en el último umbral: subir la confianza a 0,5 todavía deja 40. **El umbral de confianza no elimina
repetidas**, porque todas están seguras del mismo objeto.

## Paso 3: Apagar NMS

**Por qué**: así compruebas que la limpieza la hacía `predict`. Crea `nms_switch.py`:

```python
import cv2
from ultralytics import YOLO

image = cv2.imread("photos/bus.jpg")
for label, options in (
    ("normal", {}),
    ("sin borrar repetidas", {"iou": 1.0}),
    ("cabeza sin NMS", {"nms": False}),
):
    # El modelo se carga de nuevo porque predict prepara la red para una sola opción.
    result = YOLO("models/yolo26n.pt").predict(image, conf=0.25, verbose=False, **options)[0]
    print(f"{label:<21} cajas: {len(result.boxes)}")
```

Con `iou=1.0` solo se borraría una caja con IoU mayor que 1, y eso no existe: NMS no borra nada.

```bash
cd ~/code/vision
uv run python nms_switch.py
# normal                cajas: 5
# sin borrar repetidas  cajas: 51
# cabeza sin NMS        cajas: 5
```

Son 51 y no 48 porque `predict` recorta parte del margen gris del letterbox, y la red recibe una imagen un poco
distinta. La tercera línea usa la otra cabeza de YOLO26, que propone una sola caja por objeto.

## Paso 4: Guardar tu trabajo

```bash
cd ~/code/vision
git add raw_output.py explore_raw.py nms_switch.py
git commit -m "feat: read raw detector output"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Explico de dónde salen las 8400 casillas
- [ ] Vi las 48 cajas en `output/raw_boxes.png`
- [ ] Sé qué cambia con `iou=1.0` y con `nms=False`

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `ImportError: cannot import name 'letterbox'` | `geometry.py` está incompleto | Semana 02, práctica 01 |
| Las cajas salen corridas | Falta restar el margen o la mitad del tamaño | Compara el final de `raw_predictions` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 02 — Una CNN](02-una-cnn.md) | [Práctica 04 — IoU a mano](04-iou-a-mano.md) |
