# Práctica 02 — Una CNN

> Las mismas figuras y el mismo ciclo de la semana 03. Solo cambia la red.

**Tiempo estimado**: 1 h 15 min

## 🎯 Qué vas a conseguir

- El módulo `cnn.py`
- La medida del campo receptivo, para compararla con tu cálculo
- Una comparación justa entre las dos redes, con figuras y con tus recortes

## 📋 Antes de empezar

Termina la [práctica 01](01-una-convolucion-a-mano.md) y lee
[La CNN y el campo receptivo](../1-teoria/02-la-cnn-y-el-campo-receptivo.md). Necesitas `shapes.py`,
`models/shapes.pt` y `photos/shapes` de la semana 03.

## Paso 1: Escribir la red

**Por qué**: reutilizas `train_epoch` y `evaluate`. Así la única diferencia entre las dos pruebas es la red.
Crea `cnn.py`:

```python
"""Una CNN pequeña y un entrenamiento que conserva la mejor época."""

import copy

import torch
from torch import nn
from torch.utils.data import DataLoader

from shapes import evaluate, train_epoch


def build_cnn(num_classes):
    """Tres convoluciones. La cantidad de parámetros no depende del tamaño de la foto."""
    return nn.Sequential(
        nn.Conv2d(3, 16, kernel_size=3, padding=1),
        nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Conv2d(16, 32, kernel_size=3, padding=1),
        nn.ReLU(),
        nn.MaxPool2d(2),
        nn.Conv2d(32, 64, kernel_size=3, padding=1),
        nn.ReLU(),
        nn.AdaptiveMaxPool2d(1),
        nn.Flatten(),
        nn.Linear(64, num_classes),
    )


def fit_cnn(train_data, val_data, num_classes, epochs=30, rate=0.1, batch_size=32):
    """Entrena y devuelve el modelo de la mejor época y una fila por época."""
    torch.manual_seed(0)
    model = build_cnn(num_classes)
    optimizer = torch.optim.SGD(model.parameters(), lr=rate)
    train_loader = DataLoader(train_data, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_data, batch_size=batch_size)
    history, best_loss = [], float("inf")
    best_weights = copy.deepcopy(model.state_dict())
    for epoch in range(1, epochs + 1):
        train_loss = train_epoch(model, train_loader, optimizer)
        val_loss, accuracy = evaluate(model, val_loader)
        history.append((epoch, train_loss, val_loss, accuracy))
        if val_loss < best_loss:
            best_loss = val_loss
            best_weights = copy.deepcopy(model.state_dict())
    model.load_state_dict(best_weights)
    return model, history
```

- `nn.AdaptiveMaxPool2d(1)` deja el máximo de cada mapa, mida lo que mida.
- `state_dict()` entrega los pesos reales, que siguen cambiando. `copy.deepcopy` guarda una copia aparte.

## Paso 2: Mirar las capas

**Por qué**: compruebas con números lo que calculaste en la teoría 02. Crea `cnn_layers.py`:

```python
import torch

from cnn import build_cnn

model = build_cnn(3)
x = torch.zeros(1, 3, 32, 32)
print(f"{'entrada':<18} {tuple(x.shape)}")
for layer in model:
    x = layer(x)
    count = sum(p.numel() for p in layer.parameters())
    print(f"{type(layer).__name__:<18} {str(tuple(x.shape)):<18} parámetros={count}")
print("total:", sum(p.numel() for p in model.parameters()))

# Qué píxeles de entrada mueven el valor central de la última convolución.
backbone = model[:8]
touched = torch.zeros(32, 32, dtype=torch.bool)
torch.manual_seed(0)
for _ in range(300):
    image = torch.rand(1, 3, 32, 32, requires_grad=True)
    backbone(image)[0, :, 4, 4].sum().backward()
    touched |= (image.grad[0] != 0).any(dim=0)
rows, columns = touched.nonzero(as_tuple=True)
print(f"campo receptivo: {rows.max() - rows.min() + 1} x {columns.max() - columns.min() + 1} píxeles")
```

La segunda parte usa el gradiente de la semana 03 de otra forma: si un píxel tiene gradiente distinto de 0,
influye en la salida. Como el pooling solo deja pasar el máximo, se repite con 300 imágenes al azar y se
juntan los resultados.

```bash
cd ~/code/vision
uv run python cnn_layers.py
# entrada            (1, 3, 32, 32)
# Conv2d             (1, 16, 32, 32)    parámetros=448
# ReLU               (1, 16, 32, 32)    parámetros=0
# MaxPool2d          (1, 16, 16, 16)    parámetros=0
# Conv2d             (1, 32, 16, 16)    parámetros=4640
# ReLU               (1, 32, 16, 16)    parámetros=0
# MaxPool2d          (1, 32, 8, 8)      parámetros=0
# Conv2d             (1, 64, 8, 8)      parámetros=18496
# ReLU               (1, 64, 8, 8)      parámetros=0
# AdaptiveMaxPool2d  (1, 64, 1, 1)      parámetros=0
# Flatten            (1, 64)            parámetros=0
# Linear             (1, 3)             parámetros=195
# total: 23779
# campo receptivo: 18 x 18 píxeles
```

**Verifica** que el total y el campo receptivo son los de la teoría.

## Paso 3: Mover las figuras

**Por qué**: la semana pasada la red aplanada llegó a 1,00. ¿Reconoce figuras o memorizó posiciones? Crea
`compare_shapes.py`:

```python
"""La red de la semana 03 y la CNN frente a las mismas figuras, movidas."""

import torch
from torch.utils.data import DataLoader, TensorDataset

from cnn import fit_cnn
from shapes import build_model, evaluate, load_split

train_data, classes = load_split("photos/shapes/train")
val_data, _ = load_split("photos/shapes/val")

cnn, history = fit_cnn(train_data, val_data, len(classes))
for epoch, train_loss, val_loss, accuracy in history:
    if epoch == 1 or epoch % 5 == 0:
        print(f"época {epoch:>2}  entrenamiento={train_loss:.3f}  validación={val_loss:.3f}  exactitud={accuracy:.2f}")
torch.save({"classes": classes, "weights": cnn.state_dict()}, "models/cnn_shapes.pt")

saved = torch.load("models/shapes.pt", weights_only=True)
flat = build_model(len(classes))
flat.load_state_dict(saved["weights"])

images, labels = val_data.tensors
for pixels in (0, 2, 4):
    moved = torch.roll(images, shifts=(pixels, pixels), dims=(2, 3))
    loader = DataLoader(TensorDataset(moved, labels), batch_size=32)
    print(f"movidas {pixels} px  aplanada={evaluate(flat, loader)[1]:.2f}  cnn={evaluate(cnn, loader)[1]:.2f}")
```

`torch.roll` mueve la imagen, y lo que sale por un borde entra por el opuesto.

```bash
cd ~/code/vision
uv run python compare_shapes.py
# época  1  entrenamiento=1.090  validación=1.079  exactitud=0.49
# época  5  entrenamiento=0.843  validación=0.706  exactitud=0.67
# época 10  entrenamiento=0.050  validación=0.038  exactitud=1.00
# época 15  entrenamiento=0.009  validación=0.008  exactitud=1.00
# época 20  entrenamiento=0.004  validación=0.004  exactitud=1.00
# época 25  entrenamiento=0.003  validación=0.003  exactitud=1.00
# época 30  entrenamiento=0.002  validación=0.002  exactitud=1.00
# movidas 0 px  aplanada=1.00  cnn=1.00
# movidas 2 px  aplanada=0.89  cnn=1.00
# movidas 4 px  aplanada=0.65  cnn=1.00
```

Tus decimales pueden variar. Con las figuras en su sitio, las dos parecen iguales. Al moverlas 4 píxeles,
la aplanada baja a 0,65 y la CNN se mantiene, con 8 veces menos parámetros. **La validación original no
mostraba esa diferencia**: una exactitud solo habla de datos parecidos a los medidos.

## Paso 4: Tus recortes

**Por qué**: las figuras son fáciles. Ahora mides con tu dominio. Crea `cnn_crops.py`:

```python
"""La CNN con los recortes de tu dominio, comparada con el clasificador de la semana 03."""

import json
from pathlib import Path

from classifier import load_split, read_classes
from cnn import fit_cnn

classes = read_classes()
previous = json.loads(Path("output/classifier.json").read_text(encoding="utf-8"))
_, history = fit_cnn(
    load_split("train", classes), load_split("val", classes), len(classes), epochs=100, rate=0.05, batch_size=16
)
epoch, _, val_loss, accuracy = min(history, key=lambda row: row[2])

result = {"baseline": previous["baseline"], "flat": previous["best"]["accuracy"], "cnn": accuracy}
Path("output/cnn_crops.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(f"responder siempre lo mismo: {result['baseline']:.2f}")
print(f"red aplanada (semana 03):   {result['flat']:.2f}")
print(f"cnn:                        {result['cnn']:.2f}  (época {epoch}, pérdida {val_loss:.3f})")
```

```bash
cd ~/code/vision
uv run python cnn_crops.py
# responder siempre lo mismo: 0.33
# red aplanada (semana 03):   0.72
# cnn:                        0.89  (época 98, pérdida 0.208)
```

Esta salida es de una prueba con 22 figuras por clase, no de fotos reales. **La tuya será distinta**, y la
CNN puede no ganar: con 15 fotos por clase, una red que empieza desde cero tiene muy poco de dónde aprender.
Con 18 recortes de validación, un solo acierto mueve la exactitud 0,06, así que una diferencia pequeña no
demuestra nada. En la semana 06 partes de una red ya entrenada.

**Verifica** que existe `output/cnn_crops.json`. Lo usas en el informe del proyecto.

## Paso 5: Guardar tu trabajo

```bash
cd ~/code/vision
git add cnn.py cnn_layers.py compare_shapes.py cnn_crops.py
git commit -m "feat: add small CNN and comparison with the flat network"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] El campo receptivo medido es 18 × 18
- [ ] La CNN pasa de 0,90 con las figuras movidas 4 píxeles
- [ ] Sé cuántos recortes de diferencia hay entre mis dos redes

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `FileNotFoundError: ... models/shapes.pt` | Falta el modelo de la semana 03 | `uv run python train_shapes.py` |
| `FileNotFoundError: ... output/classifier.json` | Falta entrenar el clasificador | `uv run python classifier.py train` |
| La CNN no baja de 1,10 | La tasa no le sirve | Prueba `rate` con factores de 3 |
| `No hay recortes en photos/crops/...` | Carpeta vacía o con otro nombre | Semana 03, proyecto, paso 2 |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 01 — Una convolución a mano](01-una-convolucion-a-mano.md) | [Práctica 03 — La salida del detector](03-la-salida-del-detector.md) |
