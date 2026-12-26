# Práctica 02 — Formatos de caja

> Vas a convertir cajas en los dos sentidos. En la semana 05, tus etiquetas usan exactamente este
> formato.

**Tiempo estimado**: 45 min

## 🎯 Qué vas a conseguir

- Tres funciones nuevas en `geometry.py`
- Una prueba de ida y vuelta
- Una caja que sobrevive a un cambio de tamaño

## 📋 Antes de empezar

Termina la [práctica 01](01-letterbox.md) y lee
[Formatos de caja](../1-teoria/02-formatos-de-caja.md).

## Paso 1: Ampliar el módulo y sus pruebas

Agrega al final de `geometry.py`, dejando dos líneas en blanco antes:

```python
def clip_box(box, width, height):
    """Recorta la caja para que no se salga de la imagen."""
    x1, y1, x2, y2 = box
    return min(max(x1, 0), width), min(max(y1, 0), height), min(max(x2, 0), width), min(max(y2, 0), height)


def xyxy_to_yolo(box, width, height):
    """De esquinas en píxeles a centro, ancho y alto entre 0 y 1."""
    x1, y1, x2, y2 = box
    return (x1 + x2) / 2 / width, (y1 + y2) / 2 / height, (x2 - x1) / width, (y2 - y1) / height


def yolo_to_xyxy(box, width, height):
    """De centro, ancho y alto entre 0 y 1 a esquinas en píxeles."""
    cx, cy, w, h = box
    return (cx - w / 2) * width, (cy - h / 2) * height, (cx + w / 2) * width, (cy + h / 2) * height
```

`min(max(x1, 0), width)` se lee de adentro hacia afuera: primero sube los negativos a 0, después baja
a `width` lo que se pase.

Reemplaza todo el contenido de `test_geometry.py`. Crea de nuevo `test_geometry.py`:

```python
"""Pruebas de geometry.py. Si algo falla, Python muestra la línea exacta."""

import numpy as np

from geometry import clip_box, letterbox, to_original, xyxy_to_yolo, yolo_to_xyxy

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

# Convertir y volver devuelve la misma caja.
box = (223, 405, 345, 861)
assert np.allclose(yolo_to_xyxy(xyxy_to_yolo(box, 810, 1080), 810, 1080), box)

# Una caja que ocupa toda la foto está centrada y mide 1 x 1.
assert xyxy_to_yolo((0, 0, 810, 1080), 810, 1080) == (0.5, 0.5, 1.0, 1.0)

assert clip_box((-5, 10, 900, 50), 810, 1080) == (0, 10, 810, 50)

print("Todas las pruebas pasaron.")
```

La prueba de **ida y vuelta** es muy útil: si conviertes y deshaces la conversión, debes obtener lo
mismo. Detecta casi cualquier error en las fórmulas.

```bash
cd ~/code/vision
uv run python test_geometry.py
# Todas las pruebas pasaron.
```

**Prueba el error**: en `xyxy_to_yolo` cambia `/ 2 / height` por `/ 2 / width` y ejecuta. La prueba de
ida y vuelta falla. Déjalo como estaba.

## Paso 2: Convertir una caja real

Crea `box_formats.py`:

```python
from geometry import clip_box, xyxy_to_yolo, yolo_to_xyxy

WIDTH, HEIGHT = 810, 1080
person = (223, 405, 345, 861)

yolo = xyxy_to_yolo(person, WIDTH, HEIGHT)
print("esquinas:", person)
print("yolo:    ", [round(value, 4) for value in yolo])
print("de vuelta:", [round(value) for value in yolo_to_xyxy(yolo, WIDTH, HEIGHT)])

# Las mismas proporciones sirven para una copia a la mitad de tamaño.
print("a la mitad:", [round(value) for value in yolo_to_xyxy(yolo, WIDTH // 2, HEIGHT // 2)])

print("recortada:", clip_box((-12, 552.6, 60.4, 1100), WIDTH, HEIGHT))
```

```bash
cd ~/code/vision
uv run python box_formats.py
# esquinas: (223, 405, 345, 861)
# yolo:     [0.3506, 0.5861, 0.1506, 0.4222]
# de vuelta: [223, 405, 345, 861]
# a la mitad: [112, 202, 172, 431]
# recortada: (0, 552.6, 60.4, 1080)
```

**Verifica**: los cuatro valores de `yolo` están entre 0 y 1. Los de `a la mitad` son la mitad de los
originales. Python redondea 111,5 a 112 y 202,5 a 202: al redondear un ,5 elige el número par.

## Paso 3: Reconocer un formato ajeno

Alguien te entrega esta caja para la foto del bus, sin decir el formato: `223, 405, 122, 456`.

1. ¿Puede ser xyxy? Mira la tercera cifra.
2. ¿Qué formato es?

<details>
<summary>Ver respuesta</summary>

No es xyxy: x2 sería 122, menor que x1 = 223, y eso es imposible. Es el xywh de COCO: esquina superior
izquierda, ancho y alto. Las esquinas son (223, 405) y (223 + 122, 405 + 456) = (345, 861).

La prueba no siempre es tan clara. Si las cifras fueran posibles en varios formatos, tendrías que
dibujar la caja y mirar.

</details>

## Paso 4: Guardar tu trabajo

```bash
cd ~/code/vision
git add geometry.py test_geometry.py box_formats.py
git commit -m "feat: convert between box formats"
git status --short
```

## ✅ Resultado

- [ ] Las pruebas pasan con las cinco funciones
- [ ] Explicas cada número de la línea `yolo`
- [ ] Reconociste el formato del paso 3

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `ImportError: cannot import name 'clip_box'` | Falta guardar `geometry.py` o agregar las funciones | Revisa el paso 1 |
| `IndentationError` | Las funciones nuevas quedaron dentro de otra | `def` empieza sin espacios a la izquierda |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 01 — Letterbox](01-letterbox.md) | [Práctica 03 — Leer y crear video](03-leer-y-crear-video.md) |
