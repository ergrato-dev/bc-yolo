# Práctica 03 — Ciclo de entrenamiento

> De dos parámetros a 196 867. El ciclo es el mismo.

**Tiempo estimado**: 1 h 15 min

## 🎯 Qué vas a conseguir

- Un conjunto de 750 fotos pequeñas, igual para todos
- El módulo `shapes.py`, que reutilizas en el proyecto
- Una red entrenada, guardada y usada con fotos nuevas

## 📋 Antes de empezar

Termina la [práctica 02](02-autograd-y-tasa.md) y lee
[El ciclo de entrenamiento](../1-teoria/04-el-ciclo-de-entrenamiento.md).

## Paso 1: Fabricar las fotos

**Por qué**: con datos fabricados sabes que las etiquetas son correctas. Si algo falla, el problema está
en el código. Crea `make_shapes.py`:

```python
"""Fabrica fotos pequeñas de círculos, cuadrados y triángulos para practicar."""

from pathlib import Path

import cv2
import numpy as np

FOLDER = Path("photos/shapes")
SIZE = 32


def draw(name, rng):
    """Dibuja una figura con posición, tamaño, colores y ruido al azar."""
    background, color = int(rng.integers(0, 90)), int(rng.integers(150, 256))
    image = np.full((SIZE, SIZE, 3), background, dtype=np.uint8)
    radius = int(rng.integers(8, 13))
    cx, cy = (int(value) for value in rng.integers(13, 20, size=2))
    if name == "circulo":
        cv2.circle(image, (cx, cy), radius, (color,) * 3, -1)
    elif name == "cuadrado":
        cv2.rectangle(image, (cx - radius, cy - radius), (cx + radius, cy + radius), (color,) * 3, -1)
    else:
        points = np.array([(cx, cy - radius), (cx - radius, cy + radius), (cx + radius, cy + radius)])
        cv2.fillPoly(image, [points], (color,) * 3)
    noise = rng.normal(0, 20, image.shape)
    return np.clip(image + noise, 0, 255).astype(np.uint8)


# Semillas distintas: ninguna foto de validación se repite en entrenamiento.
for split, count, seed in (("train", 200, 0), ("val", 50, 1)):
    rng = np.random.default_rng(seed)
    for name in ("circulo", "cuadrado", "triangulo"):
        folder = FOLDER / split / name
        folder.mkdir(parents=True, exist_ok=True)
        for index in range(count):
            cv2.imwrite(str(folder / f"{index:03}.png"), draw(name, rng))
        print(f"{split}/{name}: {count} fotos")
```

La **semilla** (*seed*) fija el azar: con el mismo número salen siempre las mismas fotos.

```bash
cd ~/code/vision
uv run python make_shapes.py
# train/circulo: 200 fotos
# train/cuadrado: 200 fotos
# train/triangulo: 200 fotos
# val/circulo: 50 fotos
# val/cuadrado: 50 fotos
# val/triangulo: 50 fotos
```

**Verifica**: abre `photos/shapes/train` y mira algunas. La carpeta de cada foto es su etiqueta. Es la
forma más simple de guardar un conjunto para clasificar.

## Paso 2: Escribir el módulo

Crea `shapes.py`:

```python
"""Datos, red y ciclo de entrenamiento. Los demás programas importan este módulo."""

from pathlib import Path

import cv2
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

SIZE = 32


def load_split(folder):
    """Lee una carpeta por clase. Devuelve los datos y los nombres de las clases."""
    folder = Path(folder)
    classes = sorted(path.name for path in folder.iterdir() if path.is_dir())
    images, labels = [], []
    for label, name in enumerate(classes):
        for path in sorted((folder / name).glob("*.png")):
            image = cv2.cvtColor(cv2.imread(str(path)), cv2.COLOR_BGR2RGB)
            images.append(torch.from_numpy(image).permute(2, 0, 1).float() / 255)
            labels.append(label)
    return TensorDataset(torch.stack(images), torch.tensor(labels)), classes


def build_model(num_classes):
    """Red de dos capas: 3072 entradas, 64 neuronas ocultas y una salida por clase."""
    return nn.Sequential(
        nn.Flatten(),
        nn.Linear(3 * SIZE * SIZE, 64),
        nn.ReLU(),
        nn.Linear(64, num_classes),
    )


def train_epoch(model, loader, optimizer):
    """Recorre una vez los datos y ajusta los pesos. Devuelve la pérdida media."""
    model.train()
    total = 0.0
    for images, labels in loader:
        loss = nn.functional.cross_entropy(model(images), labels)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        total += loss.item() * len(labels)
    return total / len(loader.dataset)


@torch.no_grad()
def evaluate(model, loader):
    """Mide sin ajustar nada. Devuelve la pérdida media y la exactitud."""
    model.eval()
    total, hits = 0.0, 0
    for images, labels in loader:
        logits = model(images)
        total += nn.functional.cross_entropy(logits, labels).item() * len(labels)
        hits += (logits.argmax(dim=1) == labels).sum().item()
    return total / len(loader.dataset), hits / len(loader.dataset)


def fit(train_data, val_data, num_classes, epochs=30, rate=0.05):
    """Entrena y devuelve el modelo y una fila por época."""
    torch.manual_seed(0)
    model = build_model(num_classes)
    optimizer = torch.optim.SGD(model.parameters(), lr=rate)
    train_loader = DataLoader(train_data, batch_size=32, shuffle=True)
    val_loader = DataLoader(val_data, batch_size=32)
    history = []
    for epoch in range(1, epochs + 1):
        train_loss = train_epoch(model, train_loader, optimizer)
        val_loss, accuracy = evaluate(model, val_loader)
        history.append((epoch, train_loss, val_loss, accuracy))
    return model, history
```

- `TensorDataset` junta fotos y etiquetas. `DataLoader` las entrega en lotes y las baraja.
- `permute(2, 0, 1)` pasa de HWC a CHW, como viste en la semana 01.
- `nn.Sequential` encadena capas en orden.
- `argmax(dim=1)` da la posición del logit mayor: la clase elegida.
- En `train_epoch` están los cinco pasos de la teoría. `evaluate` no tiene ni `backward` ni `step`.

## Paso 3: Entrenar

Crea `train_shapes.py`:

```python
import torch

from shapes import build_model, fit, load_split

train_data, classes = load_split("photos/shapes/train")
val_data, _ = load_split("photos/shapes/val")
images, labels = train_data[:4]
print("clases:", classes)
print("lote:", tuple(images.shape), "| etiquetas:", labels.tolist())
print("parámetros:", sum(p.numel() for p in build_model(len(classes)).parameters()))

model, history = fit(train_data, val_data, len(classes))
for epoch, train_loss, val_loss, accuracy in history:
    if epoch == 1 or epoch % 5 == 0:
        print(f"época {epoch:>2}  entrenamiento={train_loss:.3f}  validación={val_loss:.3f}  exactitud={accuracy:.2f}")

torch.save({"classes": classes, "weights": model.state_dict()}, "models/shapes.pt")
print("guardado en models/shapes.pt")
```

```bash
cd ~/code/vision
uv run python train_shapes.py
# clases: ['circulo', 'cuadrado', 'triangulo']
# lote: (4, 3, 32, 32) | etiquetas: [0, 0, 0, 0]
# parámetros: 196867
# época  1  entrenamiento=0.998  validación=0.782  exactitud=0.62
# época  5  entrenamiento=0.463  validación=0.356  exactitud=0.85
# época 10  entrenamiento=0.257  validación=0.697  exactitud=0.71
# época 15  entrenamiento=0.258  validación=0.174  exactitud=0.94
# época 20  entrenamiento=0.212  validación=0.558  exactitud=0.75
# época 25  entrenamiento=0.034  validación=0.070  exactitud=0.99
# época 30  entrenamiento=0.020  validación=0.030  exactitud=1.00
# guardado en models/shapes.pt
```

Los decimales pueden cambiar según tu procesador.

**Verifica**:

- Los parámetros son los que contaste en la teoría 01.
- La primera pérdida está cerca de 1,10, la de una red que no sabe nada con 3 clases.
- La validación no baja en línea recta: en la época 20 empeoró y después se recuperó. Una sola época no
  permite concluir nada.

## Paso 4: Usar el modelo guardado

**Por qué**: un modelo sirve cuando otro programa puede cargarlo. Crea `predict_shape.py`:

```python
import sys

import cv2
import torch

from shapes import build_model

saved = torch.load("models/shapes.pt", weights_only=True)
model = build_model(len(saved["classes"]))
model.load_state_dict(saved["weights"])
model.eval()

image = cv2.imread(sys.argv[1])
if image is None:
    raise SystemExit(f"No se pudo leer {sys.argv[1]}")
image = cv2.cvtColor(cv2.resize(image, (32, 32)), cv2.COLOR_BGR2RGB)
batch = torch.from_numpy(image).permute(2, 0, 1).float()[None] / 255

with torch.no_grad():
    scores = model(batch)[0].softmax(dim=0)
for name, score in zip(saved["classes"], scores.tolist()):
    print(f"{name:<10} {score:.3f}")
```

`[None]` agrega la dimensión del lote: de `(3, 32, 32)` a `(1, 3, 32, 32)`. `sys.argv[1]` es lo que
escribes después del nombre del programa.

```bash
cd ~/code/vision
uv run python predict_shape.py photos/shapes/val/circulo/000.png
# circulo    0.949
# cuadrado   0.051
# triangulo  0.000
```

## Paso 5: Preguntarle algo que no conoce

```bash
cd ~/code/vision
uv run python predict_shape.py photos/bus.jpg
# circulo    0.000
# cuadrado   0.070
# triangulo  0.930
```

La foto de un bus es "triángulo" con 0,93. La red solo puede repartir entre las tres clases que conoce.
**Una exactitud de 1,00 en validación no dice nada sobre fotos de otro tipo.** Tenlo presente en tu
dominio.

## Paso 6: Guardar tu trabajo

```bash
cd ~/code/vision
git add make_shapes.py shapes.py train_shapes.py predict_shape.py
git commit -m "feat: train a shape classifier"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Hay 600 fotos de entrenamiento y 150 de validación
- [ ] La exactitud final pasa de 0,90
- [ ] `models/shapes.pt` existe y `predict_shape.py` lo usa

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `FileNotFoundError: ... photos/shapes/train` | Faltan las fotos | Repite el paso 1 |
| `mat1 and mat2 shapes cannot be multiplied` | La foto no mide 32 × 32 | Redimensiona antes de crear el tensor |
| La exactitud se queda en 0,33 | Falta `optimizer.step()` o la tasa es muy alta | Compara tu ciclo con el paso 2 |
| `Missing key(s) in state_dict` | Cambiaste la red después de guardar | Entrena de nuevo |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 02 — Autograd y tasa de aprendizaje](02-autograd-y-tasa.md) | [Práctica 04 — Leer las curvas](04-leer-las-curvas.md) |
