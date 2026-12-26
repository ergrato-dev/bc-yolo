# Práctica 02 — La imagen por dentro

> Vas a leer, crear, recortar y transformar imágenes como lo que son: números.

**Tiempo estimado**: 1 h 15 min

## 🎯 Qué vas a conseguir

- Leer la forma y los píxeles de una foto
- Crear una imagen desde cero
- Provocar y reconocer el error de BGR y RGB
- Construir a mano el tensor que recibe el modelo

## 📋 Antes de empezar

Termina la [práctica 01](01-entorno-con-uv.md). Crea cada archivo dentro de `~/code/vision` con tu
editor. Con VS Code, desde la terminal:

```bash
cd ~/code/vision
code .
```

## Paso 1: Leer una foto

**Por qué**: antes de darle una foto al modelo tienes que saber qué hay dentro. Crea `matrix.py`:

```python
import cv2

image = cv2.imread("photos/bus.jpg")

# imread no lanza una excepción si la ruta está mal: devuelve None y el
# programa se rompe más adelante, lejos de la causa.
if image is None:
    raise SystemExit("No se pudo leer photos/bus.jpg")

height, width, channels = image.shape
print("forma:", image.shape)
print("alto:", height, "| ancho:", width, "| canales:", channels)
print("tipo de cada número:", image.dtype)
print("valor mínimo y máximo:", image.min(), image.max())
print("cantidad de números:", image.size)
print("píxel en fila 600, columna 400:", image[600, 400])
```

Ejecútalo:

```bash
cd ~/code/vision
uv run python matrix.py
# forma: (1080, 810, 3)
# alto: 1080 | ancho: 810 | canales: 3
# tipo de cada número: uint8
# valor mínimo y máximo: 0 255
# cantidad de números: 2624400
# píxel en fila 600, columna 400: [200 196 201]
```

Los tres valores del píxel son parecidos entre sí, así que el color es un gris claro.

**Prueba el error**: cambia `bus.jpg` por `buss.jpg` en la línea de `imread` y ejecuta otra vez.
OpenCV muestra una advertencia y tu programa termina con el mensaje que escribiste. Quita la
comprobación de `None` y repite: ahora ves `'NoneType' object has no attribute 'shape'`, que no dice
nada sobre la ruta. Deja el archivo como estaba.

## Paso 2: Crear una imagen con números

**Por qué**: si puedes fabricar una imagen, ya no es una caja negra. Crea `draw.py`:

```python
import cv2
import numpy as np

# 60 filas, 90 columnas, 3 canales. Todo en cero es una imagen negra.
flag = np.zeros((60, 90, 3), dtype=np.uint8)

# El orden de los canales es azul, verde, rojo (BGR).
flag[:, 0:30] = [255, 0, 0]
flag[:, 30:60] = [0, 255, 0]
flag[:, 60:90] = [0, 0, 255]

cv2.imwrite("output/flag.png", flag)
print("primera fila, columnas 0, 30 y 60:")
print(flag[0, 0], flag[0, 30], flag[0, 60])
```

`flag[:, 0:30]` significa "todas las filas, columnas de la 0 a la 29".

```bash
cd ~/code/vision
uv run python draw.py
# primera fila, columnas 0, 30 y 60:
# [255   0   0] [  0 255   0] [  0   0 255]
```

Para abrir la carpeta de resultados y ver las imágenes, usa el comando de tu sistema:

```bash
cd ~/code/vision
explorer.exe output   # Windows con WSL2
xdg-open output       # Linux con escritorio
```

**Verifica**: `flag.png` muestra tres franjas: azul, verde y roja, de izquierda a derecha.

**Reto corto**: agrega una franja amarilla horizontal en las filas 0 a 9. Pista: amarillo es verde más
rojo, y las filas van antes de la coma.

<details>
<summary>Ver respuesta</summary>

Agrega esta línea antes de `cv2.imwrite`:

```python
flag[0:10, :] = [0, 255, 255]
```

</details>

## Paso 3: Provocar el error de colores

**Por qué**: este error no lanza ninguna excepción. La única defensa es haberlo visto. Crea
`channels.py`:

```python
import cv2

bgr = cv2.imread("photos/bus.jpg")
if bgr is None:
    raise SystemExit("No se pudo leer photos/bus.jpg")

rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
print("BGR:", bgr[600, 400])
print("RGB:", rgb[600, 400])

# imwrite espera BGR. Le damos RGB a propósito para ver el error.
cv2.imwrite("output/wrong_colors.jpg", rgb)
```

```bash
cd ~/code/vision
uv run python channels.py
# BGR: [200 196 201]
# RGB: [201 196 200]
```

El primer y el último número cambiaron de lugar.

**Verifica**: abre `output/wrong_colors.jpg` y compárala con `photos/bus.jpg`. El rojo y el azul
están intercambiados.

## Paso 4: Recortar y dibujar

**Por qué**: el modelo entrega cajas, y con ellas vas a recortar y a dibujar. Crea `crop.py`:

```python
import cv2

image = cv2.imread("photos/bus.jpg")
if image is None:
    raise SystemExit("No se pudo leer photos/bus.jpg")

x1, y1, x2, y2 = 223, 405, 345, 861

# Primero filas (y), después columnas (x).
person = image[y1:y2, x1:x2].copy()
print("forma del recorte:", person.shape)
cv2.imwrite("output/person.jpg", person)

cv2.rectangle(image, (x1, y1), (x2, y2), color=(0, 255, 255), thickness=3)
cv2.imwrite("output/box.jpg", image)
```

Fíjate en el orden: el recorte usa `[y, x]` y `rectangle` usa `(x, y)`.

```bash
cd ~/code/vision
uv run python crop.py
# forma del recorte: (456, 122, 3)
```

**Verifica**: 861 − 405 = 456 y 345 − 223 = 122. `output/person.jpg` muestra a una sola persona, y
`output/box.jpg` muestra la foto completa con un rectángulo amarillo.

**Prueba el error**: cambia el recorte por `image[x1:x2, y1:y2]`. No hay excepción, pero el recorte
muestra otra parte de la foto. Déjalo como estaba.

## Paso 5: Construir el tensor

**Por qué**: es lo que Ultralytics hace por ti en cada foto. Crea `to_tensor.py`:

```python
import cv2
import numpy as np
import torch


def describe(step, data):
    print(f"{step:<12} forma={tuple(data.shape)} tipo={data.dtype} "
          f"rango=[{float(data.min()):.2f}, {float(data.max()):.2f}]")


image = cv2.imread("photos/bus.jpg")
if image is None:
    raise SystemExit("No se pudo leer photos/bus.jpg")
describe("leída", image)

image = cv2.resize(image, (480, 640))
describe("reducida", image)

image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
describe("rgb", image)

image = image.astype(np.float32) / 255
describe("normalizada", image)

image = np.transpose(image, (2, 0, 1))
describe("canales", image)

tensor = torch.from_numpy(image).unsqueeze(0)
describe("lote", tensor)
```

- `np.transpose(image, (2, 0, 1))` pone primero la dimensión 2 (canales) y después la 0 y la 1.
- `unsqueeze(0)` agrega una dimensión al inicio: el lote.

```bash
cd ~/code/vision
uv run python to_tensor.py
# leída        forma=(1080, 810, 3) tipo=uint8 rango=[0.00, 255.00]
# reducida     forma=(640, 480, 3) tipo=uint8 rango=[0.00, 255.00]
# rgb          forma=(640, 480, 3) tipo=uint8 rango=[0.00, 255.00]
# normalizada  forma=(640, 480, 3) tipo=float32 rango=[0.00, 1.00]
# canales      forma=(3, 640, 480) tipo=float32 rango=[0.00, 1.00]
# lote         forma=(1, 3, 640, 480) tipo=torch.float32 rango=[0.00, 1.00]
```

**Verifica**: la última línea termina en `(1, 3, 640, 480)` con rango de 0 a 1. `resize` recibió
`(480, 640)`, es decir `(ancho, alto)`, y aun así la forma dice `(640, 480, 3)`.

## Paso 6: Guardar tu trabajo

```bash
cd ~/code/vision
git add matrix.py draw.py channels.py crop.py to_tensor.py
git commit -m "feat: explore images as arrays"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Los cinco programas imprimen lo mismo que la guía
- [ ] Viste con tus ojos el error de colores
- [ ] Sabes explicar cada línea de `to_tensor.py`

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `No se pudo leer photos/bus.jpg` | Ejecutaste desde otra carpeta | `cd ~/code/vision` |
| `ModuleNotFoundError: No module named 'cv2'` | Usaste `python` sin uv | `uv run python archivo.py` |
| No aparece la imagen en `output/` | La carpeta no existe: `imwrite` devuelve `False` sin fallar | `mkdir -p ~/code/vision/output` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 01 — Entorno con uv](01-entorno-con-uv.md) | [Práctica 03 — Primera detección](03-primera-deteccion.md) |
