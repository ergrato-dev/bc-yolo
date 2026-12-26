# Práctica 01 — Letterbox

> Vas a escribir la función que casi todos los detectores llevan por dentro, y a comprobarla con
> números calculados a mano.

**Tiempo estimado**: 1 h 15 min

## 🎯 Qué vas a conseguir

- El módulo `geometry.py`, que usas el resto del bootcamp
- Tus primeras pruebas automáticas
- Cajas devueltas correctamente a la foto original

## 📋 Antes de empezar

Termina la [Semana 01](../../week-01-imagen_como_matriz_y_primera_inferencia/README.md) y lee
[Redimensionar sin deformar](../1-teoria/01-redimensionar-sin-deformar.md). Actualiza tu copia del
bootcamp:

```bash
cd ~/code/bc-yolo
git pull
```

Todos los archivos se crean en `~/code/vision`.

## Paso 1: Calcular a mano

**Por qué**: necesitas un resultado conocido para saber si el código está bien. Para una foto de 200 de
ancho por 100 de alto, llevada a 640 × 640, calcula en papel la escala, el tamaño nuevo y el margen.

<details>
<summary>Ver respuesta</summary>

- Escala: el menor entre 640 / 200 = 3,2 y 640 / 100 = 6,4. Es 3,2.
- Tamaño nuevo: 640 × 320.
- Margen: (640 − 320) / 2 = 160 arriba y abajo, 0 a los lados.

La escala es mayor que 1 porque la foto se agranda.

</details>

## Paso 2: Escribir el módulo

Crea `geometry.py`:

```python
"""Geometría de imágenes y cajas. Los demás programas importan este módulo."""

import cv2
import numpy as np


def letterbox(image, size=640):
    """Reduce o amplía sin deformar y rellena con gris hasta un cuadrado de size.

    Devuelve la imagen, la escala aplicada y el margen (izquierdo, superior).
    Sin la escala y el margen no se puede volver a la foto original.
    """
    height, width = image.shape[:2]
    scale = min(size / width, size / height)
    new_width, new_height = round(width * scale), round(height * scale)
    left, top = (size - new_width) // 2, (size - new_height) // 2

    canvas = np.full((size, size, 3), 114, dtype=np.uint8)
    canvas[top:top + new_height, left:left + new_width] = cv2.resize(
        image, (new_width, new_height)
    )
    return canvas, scale, (left, top)


def to_original(box, scale, margin):
    """Lleva una caja x1, y1, x2, y2 del letterbox a la foto original."""
    left, top = margin
    x1, y1, x2, y2 = box
    return (x1 - left) / scale, (y1 - top) / scale, (x2 - left) / scale, (y2 - top) / scale
```

- `np.full((size, size, 3), 114)` crea el cuadrado gris.
- `//` es la división entera. El margen debe ser entero porque se usa como índice.
- La asignación a `canvas[top:..., left:...]` pega la foto en el centro. Primero filas, después
  columnas.

Un **módulo** es un archivo con funciones que otros programas importan. Este no imprime nada.

## Paso 3: Probarlo

**Por qué**: un `assert` comprueba que algo es verdadero y detiene el programa si no lo es. Así
descubres un error hoy, y no dentro de diez semanas. Crea `test_geometry.py`:

```python
"""Pruebas de geometry.py. Si algo falla, Python muestra la línea exacta."""

import numpy as np

from geometry import letterbox, to_original

# Foto horizontal: sobra espacio arriba y abajo.
image = np.zeros((100, 200, 3), dtype=np.uint8)
canvas, scale, margin = letterbox(image)
assert canvas.shape == (640, 640, 3)
assert scale == 3.2
assert margin == (0, 160)

# La franja de relleno es gris y la foto empieza justo después.
assert canvas[159, 0].tolist() == [114, 114, 114]
assert canvas[160, 0].tolist() == [0, 0, 0]

# La foto completa, vista en el letterbox, vuelve a medir 200 x 100.
assert np.allclose(to_original((0, 160, 640, 480), scale, margin), (0, 0, 200, 100))

print("Todas las pruebas pasaron.")
```

Los números son los que calculaste en el paso 1. `np.allclose` compara decimales con una tolerancia
pequeña, porque `0.1 + 0.2` no da exactamente `0.3` en un computador.

```bash
cd ~/code/vision
uv run python test_geometry.py
# Todas las pruebas pasaron.
```

**Prueba el error**: cambia `min` por `max` en `geometry.py` y ejecuta otra vez. Aparece `could not
broadcast input array`: la foto ya no cabe en el cuadrado. Vuelve a poner `min`.

## Paso 4: Comparar con estirar

Crea `compare_resize.py`:

```python
import cv2

from geometry import letterbox

image = cv2.imread("photos/zidane.jpg")
if image is None:
    raise SystemExit("No se pudo leer photos/zidane.jpg")

stretched = cv2.resize(image, (640, 640))
canvas, scale, margin = letterbox(image)

height, width = image.shape[:2]
print("original:", width, "x", height, "| proporción:", round(width / height, 2))
print("estirada: 640 x 640 | proporción: 1.0")
print("letterbox: escala", scale, "| margen izquierdo y superior", margin)

cv2.imwrite("output/stretched.jpg", stretched)
cv2.imwrite("output/letterbox.jpg", canvas)
```

```bash
cd ~/code/vision
uv run python compare_resize.py
# original: 1280 x 720 | proporción: 1.78
# estirada: 640 x 640 | proporción: 1.0
# letterbox: escala 0.5 | margen izquierdo y superior (0, 140)
```

Para abrir la carpeta de resultados y ver las imágenes, usa el comando de tu sistema:

```bash
cd ~/code/vision
explorer.exe output   # Windows con WSL2
xdg-open output       # Linux con escritorio
```

**Verifica**: en `stretched.jpg` las personas se ven alargadas. En `letterbox.jpg` conservan su forma y
hay franjas grises arriba y abajo.

## Paso 5: Volver a la foto original

**Por qué**: aquí se junta todo. Le das al modelo tu *letterbox* y conviertes sus cajas. Crea
`letterbox_detect.py`:

```python
import cv2
from ultralytics import YOLO

from geometry import letterbox, to_original

image = cv2.imread("photos/zidane.jpg")
if image is None:
    raise SystemExit("No se pudo leer photos/zidane.jpg")

model = YOLO("models/yolo26n.pt")
canvas, scale, margin = letterbox(image)
result = model.predict(canvas, conf=0.5, verbose=False)[0]

for box in result.boxes:
    inside = box.xyxy[0].tolist()
    outside = to_original(inside, scale, margin)
    name = result.names[int(box.cls)]
    print(f"{name:<7} letterbox={[round(v) for v in inside]} original={[round(v) for v in outside]}")
```

```bash
cd ~/code/vision
uv run python letterbox_detect.py
# person  letterbox=[371, 160, 575, 494] original=[743, 40, 1151, 708]
# person  letterbox=[60, 241, 493, 496] original=[120, 203, 986, 713]
# tie     letterbox=[218, 357, 263, 498] original=[437, 435, 526, 716]
```

Puedes ver diferencias de unos píxeles según tu procesador.

**Verifica** la primera caja a mano: (160 − 140) / 0,5 = 40. Coincide con la y de `original`. La x del
*letterbox* se imprime redondeada, pero se calcula con decimales: por eso sale 743 y no 742.

## Paso 6: Guardar tu trabajo

```bash
cd ~/code/vision
git add geometry.py test_geometry.py compare_resize.py letterbox_detect.py
git commit -m "feat: add letterbox geometry"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Las pruebas pasan
- [ ] Viste la diferencia entre estirar y hacer *letterbox*
- [ ] Convertiste una caja a mano y coincidió

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `ModuleNotFoundError: No module named 'geometry'` | El archivo está en otra carpeta | Déjalo en `~/code/vision` |
| `AssertionError` | Una fórmula no coincide | Lee la línea que indica Python y compárala con el paso 1 |
| `TypeError: slice indices must be integers` | Usaste `/` en el margen | Usa `//` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Tiempo real y presupuesto por fotograma](../1-teoria/04-tiempo-real-y-presupuesto.md) | [Práctica 02 — Formatos de caja](02-formatos-de-caja.md) |
