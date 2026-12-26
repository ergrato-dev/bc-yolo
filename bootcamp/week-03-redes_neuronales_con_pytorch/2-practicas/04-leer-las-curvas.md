# Práctica 04 — Leer las curvas

> Cuatro entrenamientos, tres de ellos dañados a propósito. Al terminar sabrás qué mirar cuando el tuyo
> salga mal.

**Tiempo estimado**: 1 h

## 🎯 Qué vas a conseguir

- Cuatro gráficas de pérdida para comparar
- Reconocer sobreajuste, etiquetas mal puestas y tasa alta
- Una lista de revisión para tus propios modelos

## 📋 Antes de empezar

Termina la [práctica 03](03-ciclo-de-entrenamiento.md): se usan sus fotos y `shapes.py`.

## Paso 1: Predecir

**Por qué**: si adivinas antes de mirar, detectas lo que no habías entendido. Escribe en papel qué
esperas de la pérdida de entrenamiento y de la de validación en cada caso:

| Nombre | Qué cambia |
|---|---|
| `normal` | Nada: 600 fotos, 60 épocas |
| `few` | Solo 10 fotos por clase, 300 épocas |
| `shuffled` | Las etiquetas están barajadas: no corresponden a la foto |
| `high_rate` | La tasa pasa de 0,05 a 2,0 |

## Paso 2: Ejecutar los cuatro

Crea `diagnose.py`:

```python
"""Cuatro entrenamientos para aprender a leer las curvas."""

import cv2
import numpy as np
import torch
from torch.utils.data import Subset, TensorDataset

from shapes import fit, load_split

COLORS = {"entrenamiento": (255, 166, 88), "validacion": (34, 153, 210)}  # BGR


def draw_curves(name, history):
    """Dibuja las dos pérdidas en output/. El eje vertical llega hasta 2."""
    canvas = np.full((360, 640, 3), 255, dtype=np.uint8)
    for column, (label, color) in enumerate(COLORS.items(), start=1):
        points = [
            (40 + 560 * (row[0] - 1) // (len(history) - 1), int(320 - 280 * min(row[column], 2) / 2))
            for row in history
        ]
        cv2.polylines(canvas, [np.array(points)], False, color, 2)
        cv2.putText(canvas, label, (420, 30 * column), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
    cv2.imwrite(f"output/curve_{name}.png", canvas)


train_data, classes = load_split("photos/shapes/train")
val_data, _ = load_split("photos/shapes/val")

# Diez fotos por clase: las clases van seguidas, de 200 en 200.
few = Subset(train_data, [start + i for start in (0, 200, 400) for i in range(10)])

# Las mismas fotos con las respuestas barajadas: no queda nada que aprender.
images, labels = train_data.tensors
order = torch.randperm(len(labels), generator=torch.Generator().manual_seed(0))
shuffled = TensorDataset(images, labels[order])

for name, data, epochs, rate in (
    ("normal", train_data, 60, 0.05),
    ("few", few, 300, 0.05),
    ("shuffled", shuffled, 60, 0.05),
    ("high_rate", train_data, 60, 2.0),
):
    _, history = fit(data, val_data, len(classes), epochs=epochs, rate=rate)
    _, train_loss, val_loss, accuracy = history[-1]
    best = min(history, key=lambda row: row[2])
    print(
        f"{name:<10} entrenamiento={train_loss:.3f}  validación={val_loss:.3f}"
        f"  exactitud={accuracy:.2f}  mejor época={best[0]}"
    )
    draw_curves(name, history)
```

- `Subset` toma solo las posiciones indicadas de un conjunto.
- `cv2.polylines` une puntos con líneas. En OpenCV la `y` crece hacia abajo, por eso se resta de 320.

```bash
cd ~/code/vision
uv run python diagnose.py
# normal     entrenamiento=0.004  validación=0.013  exactitud=1.00  mejor época=59
# few        entrenamiento=0.006  validación=0.665  exactitud=0.77  mejor época=50
# shuffled   entrenamiento=0.854  validación=1.535  exactitud=0.23  mejor época=1
# high_rate  entrenamiento=1.118  validación=1.128  exactitud=0.33  mejor época=19
```

Tus decimales pueden variar. Lo importante es el patrón.

**Verifica** que existen las gráficas y ábrelas:

```bash
cd ~/code/vision
ls output/curve_*
# output/curve_few.png  output/curve_high_rate.png  output/curve_normal.png  output/curve_shuffled.png
```

## Paso 3: Interpretar

Compara con lo que escribiste en el paso 1.

<details>
<summary>Ver interpretación</summary>

- **normal**: las dos pérdidas terminan cerca de 0. Aprendió.
- **few**: entrenamiento 0,006 y validación 0,665. Memorizó 30 fotos: es **sobreajuste**. Su mejor época
  fue la 50; las 250 restantes no mejoraron la validación.
- **shuffled**: el entrenamiento baja un poco porque empieza a memorizar respuestas al azar, y la
  validación empeora desde la primera época. Es la señal de **etiquetas mal puestas**.
- **high_rate**: las dos se quedan cerca de 1,10, la pérdida de no saber nada, y la exactitud es 0,33.
  Una **tasa alta** dañó la red.

</details>

## Paso 4: Probar un arreglo

**Por qué**: un diagnóstico se confirma cambiando **una sola cosa**. En la lista del final, cambia la
tasa de `high_rate` de `2.0` a `0.05` y ejecuta otra vez. Su línea queda igual que la de `normal`.
Devuelve el valor a `2.0`.

## Paso 5: Tu lista de revisión

Úsala en el proyecto, en este orden:

1. **Mira los datos.** Abre diez fotos de cada carpeta. ¿Las etiquetas son correctas?
2. **¿La primera pérdida se acerca a -ln(1 / clases)?** Si es mucho mayor, revisa que los valores vayan
   de 0 a 1.
3. **¿Baja la de entrenamiento?** Si no, cambia la tasa por factores de 3 o de 10.
4. **¿Baja la de validación?** Si solo baja la de entrenamiento, faltan datos variados.
5. **¿Superas la línea base?** Si no, el modelo todavía no aporta nada.

## Paso 6: Guardar tu trabajo

```bash
cd ~/code/vision
git add diagnose.py
git commit -m "feat: add training diagnosis"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Hay cuatro gráficas en `output/`
- [ ] Distingo sobreajuste de etiquetas mal puestas
- [ ] Sé qué reviso primero cuando un modelo no aprende

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| No aparecen las gráficas y no hay error | No existe `output/`: `cv2.imwrite` no la crea | `mkdir -p ~/code/vision/output` |
| `few` sale tan bien como `normal` | Las posiciones no tienen 10 fotos por clase | Revisa `(0, 200, 400)` |
| `IndexError: index ... is out of bounds` | Tienes menos fotos | Repite el paso 1 de la práctica 03 |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 03 — Ciclo de entrenamiento](03-ciclo-de-entrenamiento.md) | [Proyecto — Clasificador de recortes](../3-proyecto/README.md) |
