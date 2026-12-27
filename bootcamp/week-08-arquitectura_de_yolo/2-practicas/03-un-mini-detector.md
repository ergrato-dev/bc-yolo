# Práctica 03 — Un mini-detector

> Unas 150 líneas, un minuto y un detector entrenado desde cero. Todo lo que hay adentro lo escribiste tú.

**Tiempo estimado**: 1 h 30 min

## 🎯 Qué vas a conseguir

- `mini_detector.py`, un detector completo con sus tres partes
- La medida de lo que aporta el cuello

## 📋 Antes de empezar

- Termina la [práctica 02](02-asignar-casillas.md)
- Ten a mano `boxes.py` (semana 04) y `metrics.py` (semana 07): el programa los reutiliza

## Paso 1: Entender el plan

**Por qué**: el archivo es largo. Con el mapa a la vista, cada parte se lee sola.

| Pieza | Qué hace | De dónde sale |
|---|---|---|
| `make_scene` | Dibuja de una a tres figuras y anota sus cajas | Como `make_shapes.py`, semana 03 |
| `MiniDetector` | Backbone, cuello y cabeza | Teorías 01 y 02 |
| `detection_loss` | Asigna casillas y mide el error | Teorías 03 y 04 |
| `detect` | Umbral y NMS | Semana 04 |
| `score` | mAP50 | Semana 07 |

Se diferencia de YOLO en tres cosas: usa una sola cuadrícula de 16 × 16, una asignación fija y figuras sencillas. Las ideas son las
mismas.

## Paso 2: Escribir el programa

Crea `mini_detector.py`:

```python
"""Un detector completo en miniatura: backbone, cuello, cabeza, asignación, pérdida y limpieza.

Uso:
    uv run python mini_detector.py
"""

import cv2
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

from assignment import assign, cell_centers, pair_iou
from boxes import nms
from metrics import class_ap

CLASSES = ("circulo", "cuadrado", "triangulo")
SIZE, STRIDE = 128, 8
GRID = SIZE // STRIDE
CENTERS = cell_centers(GRID, STRIDE)


def make_scene(rng):
    """Dibuja de una a tres figuras. Devuelve la imagen, las clases y las cajas."""
    image = np.full((SIZE, SIZE, 3), rng.integers(0, 90), dtype=np.uint8)
    labels, boxes = [], []
    # Cada figura va en un cuarto distinto de la imagen: así no se tapan.
    for corner in rng.permutation(4)[: rng.integers(1, 4)]:
        label, radius = int(rng.integers(3)), int(rng.integers(8, 25))
        cx, cy = (int(rng.integers(radius, 64 - radius)) + 64 * int(side) for side in (corner % 2, corner // 2))
        color = tuple(int(value) for value in rng.integers(130, 256, size=3))
        box = (cx - radius, cy - radius, cx + radius, cy + radius)
        if label == 0:
            cv2.circle(image, (cx, cy), radius, color, -1)
        elif label == 1:
            cv2.rectangle(image, box[:2], box[2:], color, -1)
        else:
            cv2.fillPoly(image, [np.array([(cx, box[1]), (box[0], box[3]), (box[2], box[3])])], color)
        labels.append(label)
        boxes.append(box)
    noisy = np.clip(image + rng.normal(0, 15, image.shape), 0, 255).astype(np.uint8)
    return noisy, torch.tensor(labels), torch.tensor(boxes, dtype=torch.float)


def to_batch(images):
    return torch.from_numpy(np.stack(images)).permute(0, 3, 1, 2).float() / 255


def block(inputs, outputs, stride=1):
    """El bloque Conv de YOLO: convolución, normalización y activación."""
    return nn.Sequential(
        nn.Conv2d(inputs, outputs, 3, stride, padding=1, bias=False), nn.BatchNorm2d(outputs), nn.SiLU()
    )


class MiniDetector(nn.Module):
    def __init__(self, classes=len(CLASSES)):
        super().__init__()
        # Backbone: reduce la imagen y aprende qué hay.
        self.to8 = nn.Sequential(block(3, 16, 2), block(16, 32, 2), block(32, 64, 2))
        self.to16 = nn.Sequential(block(64, 128, 2), block(128, 128))
        # Cuello: une lo que se sabe a stride 16 con la posición precisa de stride 8.
        self.neck = block(64 + 128, 64)
        # Cabeza: dos ramas, una para la clase y otra para la caja.
        self.classify = nn.Conv2d(64, classes, 1)
        self.locate = nn.Conv2d(64, 4, 1)
        # Al empezar, cada casilla da una confianza de 0,01: casi todas son fondo.
        nn.init.constant_(self.classify.bias, -4.6)

    def forward(self, images):
        """Devuelve puntajes (lote, casillas, clases) y cajas xyxy en píxeles (lote, casillas, 4)."""
        fine = self.to8(images)
        coarse = F.interpolate(self.to16(fine), scale_factor=2)
        features = self.neck(torch.cat([fine, coarse], dim=1))
        scores = self.classify(features).flatten(2).transpose(1, 2)
        # Cuatro distancias desde el centro de la casilla: izquierda, arriba, derecha y abajo.
        left, top, right, bottom = (F.softplus(self.locate(features)) * STRIDE).flatten(2).unbind(1)
        x, y = CENTERS.T
        return scores, torch.stack([x - left, y - top, x + right, y + bottom], dim=2)


def detection_loss(scores, boxes, labels, truths):
    """Pérdida de clase y de caja de un lote. labels y truths tienen un elemento por imagen."""
    targets, ious = torch.zeros_like(scores), []
    for i, (names, real) in enumerate(zip(labels, truths)):
        owner = assign(CENTERS, real)
        cells = (owner >= 0).nonzero().flatten()
        targets[i, cells, names[owner[cells]]] = 1
        ious.append(pair_iou(boxes[i, cells], real[owner[cells]]))
    ious = torch.cat(ious)
    # La clase se corrige en todas las casillas; la caja, solo en las que responden por un objeto.
    class_loss = F.binary_cross_entropy_with_logits(scores, targets, reduction="sum") / max(len(ious), 1)
    return class_loss, (1 - ious).sum() / max(len(ious), 1)


@torch.no_grad()
def detect(model, image, conf=0.25):
    """Devuelve [(clase, confianza, caja), ...] de una imagen, ya sin repetidas."""
    scores, boxes = model.eval()(to_batch([image]))
    confidence, labels = scores[0].sigmoid().max(dim=1)
    result = []
    for label, name in enumerate(CLASSES):
        chosen = ((labels == label) & (confidence >= conf)).nonzero().flatten()
        if len(chosen):
            found, values = boxes[0, chosen].numpy(), confidence[chosen].numpy()
            result += [(name, float(values[i]), tuple(found[i].tolist())) for i in nms(found, values, 0.5)]
    return result


def score(model, scenes):
    """mAP50 con tu class_ap de la semana 07."""
    truths = {
        i: [(CLASSES[label], tuple(box)) for label, box in zip(labels.tolist(), boxes.tolist())]
        for i, (_, labels, boxes) in enumerate(scenes)
    }
    found = {i: detect(model, image, conf=0.01) for i, (image, _, _) in enumerate(scenes)}
    return sum(class_ap(found, truths, name) for name in CLASSES) / len(CLASSES)


def main():
    torch.manual_seed(0)
    train_rng, val_rng = np.random.default_rng(0), np.random.default_rng(1)
    train = [make_scene(train_rng) for _ in range(400)]
    val = [make_scene(val_rng) for _ in range(100)]
    model = MiniDetector()
    print(f"parámetros: {sum(p.numel() for p in model.parameters()):,}, casillas: {len(CENTERS)}")
    optimizer = torch.optim.AdamW(model.parameters(), lr=0.002)
    for epoch in range(1, 21):
        model.train()
        totals, order = np.zeros(2), torch.randperm(len(train)).tolist()
        for start in range(0, len(order), 16):
            images, labels, truths = zip(*(train[i] for i in order[start:start + 16]))
            class_loss, box_loss = detection_loss(*model(to_batch(images)), labels, truths)
            optimizer.zero_grad()
            (class_loss + 2 * box_loss).backward()
            optimizer.step()
            totals += len(images) * np.array([class_loss.item(), box_loss.item()])
        if epoch in (1, 2, 5, 10, 15, 20):
            class_mean, box_mean = totals / len(train)
            print(f"época {epoch:>2}  clase {class_mean:.3f}  caja {box_mean:.3f}  mAP50 {score(model, val):.3f}")
    torch.save(model.state_dict(), "models/mini.pt")

    image = val[1][0].copy()
    for name, confidence, box in detect(model, image):
        x1, y1, x2, y2 = (round(value) for value in box)
        cv2.rectangle(image, (x1, y1), (x2, y2), (255, 166, 88), 1)
        print(f"{name} {confidence:.2f} ({x1}, {y1}, {x2}, {y2})")
    cv2.imwrite("output/mini_detector.png", cv2.resize(image, None, fx=4, fy=4, interpolation=cv2.INTER_NEAREST))


if __name__ == "__main__":
    main()
```

Fíjate en estas líneas:

- `F.interpolate(..., scale_factor=2)` es el Upsample y `torch.cat`, el Concat.
- `F.softplus` vuelve positivo cualquier número. Una distancia no puede ser negativa.
- `flatten(2)` pasa de una cuadrícula de 16 × 16 a una lista de 256 casillas.
- `targets[i, cells, names[owner[cells]]] = 1` escribe un 1 en la clase correcta de cada casilla positiva. Lo demás queda en 0.
- `2 * box_loss` es un peso, como los de Ultralytics.

## Paso 3: Entrenar

Escribe antes tu predicción: ¿qué baja más rápido, la pérdida de clase o la de caja?

```bash
cd ~/code/vision
uv run python mini_detector.py
# parámetros: 356,567, casillas: 256
# época  1  clase 2.499  caja 0.416  mAP50 0.511
# época  2  clase 1.221  caja 0.262  mAP50 0.991
# época  5  clase 0.425  caja 0.177  mAP50 0.999
# época 10  clase 0.163  caja 0.129  mAP50 1.000
# época 15  clase 0.077  caja 0.111  mAP50 1.000
# época 20  clase 0.045  caja 0.094  mAP50 1.000
# circulo 1.00 (16, 21, 55, 60)
# circulo 0.98 (90, 11, 113, 34)
# cuadrado 1.00 (23, 75, 53, 105)
```

Tarda alrededor de un minuto en un equipo de 8 núcleos. Los decimales pueden variar un poco en el tuyo.

**Verifica**: abre `output/mini_detector.png`. Cada figura tiene una sola caja. La pérdida de caja de 0,094 significa un IoU medio de
0,906.

El mAP50 llega a 1 porque las figuras son fáciles y las de validación se dibujan igual que las de entrenamiento. **No es una señal de
que tu detector sea mejor que YOLO.**

## Paso 4: Quitar el cuello

**Por qué**: decir que una pieza sirve no basta. Se quita y se mide. Esto se llama **ablación** (*ablation*), y en la semana 09 la usas
con método.

En `forward`, multiplica por cero el mapa que viene de abajo:

```python
        features = self.neck(torch.cat([fine, coarse * 0], dim=1))
```

La cabeza queda solo con el mapa fino. Ejecuta otra vez:

```text
época  1  clase 2.772  caja 0.475  mAP50 0.304
época  2  clase 1.893  caja 0.318  mAP50 0.874
época  5  clase 0.997  caja 0.260  mAP50 0.909
época 10  clase 0.665  caja 0.226  mAP50 0.957
época 15  clase 0.494  caja 0.216  mAP50 0.961
época 20  clase 0.345  caja 0.200  mAP50 0.972
```

La pérdida de caja termina en 0,200, más del doble. Sin el mapa grueso, el campo receptivo de cada casilla
es de 31 píxeles, y las figuras miden hasta 48: no alcanza a ver los bordes de las grandes.

**Deshaz el cambio** y ejecuta de nuevo: `models/mini.pt` debe quedar con la versión completa.

## Paso 5: Una sola casilla por objeto

En `detection_loss`, cambia `assign(CENTERS, real)` por `assign(CENTERS, real, topk=1)`. Ejecuta y compara la época 1 y la 20:

```text
época  1  clase 6.555  caja 0.370  mAP50 0.572
época 20  clase 0.038  caja 0.091  mAP50 0.993
```

Con estas figuras casi no se nota al final: 0,993 frente a 1,000. En la época 2 iba por 0,943 y la versión normal, por 0,991. Aprende
más despacio, porque recibe menos ejemplos positivos. Es la desventaja de la cabeza uno a uno de YOLO26.

No compares las pérdidas de clase de las dos versiones: se dividen entre la cantidad de casillas positivas, que ahora es otra.
**Deshaz el cambio** y ejecuta una última vez.

## Paso 6: Guardar tu trabajo

```bash
cd ~/code/vision
git add mini_detector.py
git commit -m "feat: train a miniature detector"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Señalo en el código el backbone, el cuello y la cabeza
- [ ] Medí cuánto aporta el cuello
- [ ] `models/mini.pt` es de la versión sin cambios

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| El mAP50 queda cerca de 0 | `x` e `y` cambiados al armar las cajas | Compara el final de `forward` |
| `Sizes of tensors must match` | Falta agrandar antes de concatenar | Revisa `F.interpolate` |
| La pérdida de clase empieza en cientos | Falta el sesgo de −4,6 | Es la cuenta de la teoría 04, sección 2 |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 02 — Asignar casillas](02-asignar-casillas.md) | [Práctica 04 — Medir la velocidad](04-medir-la-velocidad.md) |
