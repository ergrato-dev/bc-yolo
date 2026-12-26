# Práctica 01 — Una convolución a mano

> Dos bucles y una suma. Después compruebas que PyTorch hace lo mismo.

**Tiempo estimado**: 1 h

## 🎯 Qué vas a conseguir

- La función `convolve`, escrita por ti y con pruebas
- Tres imágenes que muestran qué busca cada kernel

## 📋 Antes de empezar

Lee [La convolución](../1-teoria/01-la-convolucion.md). Actualiza el material:

```bash
cd ~/code/bc-yolo
git pull
```

## Paso 1: Escribir la función

**Por qué**: si la escribes una vez, `nn.Conv2d` deja de ser una caja negra. Crea `convolution.py`:

```python
"""La convolución escrita a mano, sin librerías de redes."""

import numpy as np


def convolve(image, kernel, stride=1):
    """Desliza el kernel sobre una imagen en gris y suma los productos en cada posición."""
    size = kernel.shape[0]
    height = (image.shape[0] - size) // stride + 1
    width = (image.shape[1] - size) // stride + 1
    output = np.zeros((height, width))
    for row in range(height):
        for column in range(width):
            top, left = row * stride, column * stride
            window = image[top:top + size, left:left + size]
            output[row, column] = (window * kernel).sum()
    return output
```

- `//` divide y redondea hacia abajo. Es la fórmula de la teoría sin padding.
- `image[a:b, c:d]` recorta la ventana. `window * kernel` multiplica número a número.

## Paso 2: Probarla

**Por qué**: comparas con un caso que calculaste en papel y con PyTorch. Crea `test_convolution.py`:

```python
"""Pruebas de convolution.py. Si algo falla, Python muestra la línea exacta."""

import numpy as np
import torch

from convolution import convolve

VERTICAL_EDGE = np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])

# Oscuro a la izquierda y claro a la derecha, como en la teoría 01.
image = np.array([[0, 0, 9, 9, 9]] * 5)
assert convolve(image, VERTICAL_EDGE).tolist() == [[27, 27, 0]] * 3

# Una zona lisa no tiene bordes.
assert not convolve(np.full((5, 5), 7), VERTICAL_EDGE).any()

# Con stride 2, de 7 posiciones quedan 3: las que empiezan en 0, 2 y 4.
assert convolve(np.zeros((7, 7)), VERTICAL_EDGE, stride=2).shape == (3, 3)

# PyTorch hace la misma cuenta.
rng = np.random.default_rng(0)
image, kernel = rng.random((20, 30)), rng.random((3, 3))
expected = torch.nn.functional.conv2d(
    torch.from_numpy(image)[None, None], torch.from_numpy(kernel)[None, None], stride=2
)
assert np.allclose(convolve(image, kernel, stride=2), expected[0, 0].numpy())

print("convolution.py: todas las pruebas pasan")
```

`[None, None]` agrega las dimensiones de lote y canal, que PyTorch exige. `np.allclose` compara y acepta
diferencias mínimas de redondeo.

```bash
cd ~/code/vision
uv run python test_convolution.py
# convolution.py: todas las pruebas pasan
```

**Prueba el error**: cambia `+ 1` por `+ 0` en `height` y ejecuta. Falla la primera prueba con
`AssertionError`, porque falta una fila. Deja el código como estaba.

## Paso 3: Usarla con una foto

**Por qué**: con una foto real ves qué responde cada kernel. Crea `edges.py`:

```python
import cv2
import numpy as np

from convolution import convolve

KERNELS = {
    "vertical": np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]]),
    "horizontal": np.array([[-1, -1, -1], [0, 0, 0], [1, 1, 1]]),
    "blur": np.full((3, 3), 1 / 9),
}

image = cv2.imread("photos/bus.jpg", cv2.IMREAD_GRAYSCALE)
image = cv2.resize(image, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
print("entrada:", image.shape)
for name, kernel in KERNELS.items():
    result = convolve(image.astype(float), kernel)
    print(f"{name:<10} salida={result.shape}  mínimo={result.min():.0f}  máximo={result.max():.0f}")
    # Los bordes pueden dar negativo: interesa su fuerza, no su signo.
    cv2.imwrite(f"output/edges_{name}.png", np.clip(np.abs(result), 0, 255).astype(np.uint8))
```

El kernel `blur` promedia nueve vecinos, así que desenfoca.

```bash
cd ~/code/vision
uv run python edges.py
# entrada: (540, 405)
# vertical   salida=(538, 403)  mínimo=-680  máximo=655
# horizontal salida=(538, 403)  mínimo=-611  máximo=621
# blur       salida=(538, 403)  mínimo=0  máximo=255
```

**Verifica**:

- La salida pierde 2 filas y 2 columnas, como dice la fórmula.
- Abre `output/edges_vertical.png` y `output/edges_horizontal.png`. En la primera destacan los marcos de las
  ventanas y los costados de las personas. En la segunda, el techo del bus.
- Un mínimo negativo es un borde en sentido contrario: de claro a oscuro.

## Paso 4: Guardar tu trabajo

```bash
cd ~/code/vision
git add convolution.py test_convolution.py edges.py
git commit -m "feat: add convolution from scratch"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Las pruebas pasan y coinciden con PyTorch
- [ ] Hay tres imágenes `edges_` en `output/`
- [ ] Calculo a mano el 27 de la primera prueba

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `operands could not be broadcast together` | La ventana se sale de la imagen | Revisa `height` y `width` |
| `Assertion failed) !ssize.empty()` en `resize` | Falta `photos/bus.jpg` | Repite la copia de la semana 01 |
| Tarda varios segundos | Los bucles de Python son lentos | Es normal: PyTorch hace esta cuenta en código optimizado |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [IoU y NMS](../1-teoria/04-iou-y-nms.md) | [Práctica 02 — Una CNN](02-una-cnn.md) |
