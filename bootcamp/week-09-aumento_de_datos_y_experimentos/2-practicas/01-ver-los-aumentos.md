# Práctica 01 — Ver los aumentos

> Antes de pedirle a la red que aprenda de una foto alterada, comprueba que tú todavía reconoces el objeto.

**Tiempo estimado**: 45 min

## 🎯 Qué vas a conseguir

- `augment.py`, con tres aumentos que mueven también las cajas
- Una lista de qué aumentos admite tu dominio

## 📋 Antes de empezar

- Lee [Aumento de datos](../1-teoria/01-aumento-de-datos.md) y [Hiperparámetros](../1-teoria/02-hiperparametros.md)
- Ten `datasets/v1` en tu equipo

## Paso 1: Programar tres aumentos

**Por qué**: Ultralytics ya los trae y al entrenar usas los suyos. Escribirlos una vez te muestra dónde se puede equivocar una etiqueta.

Crea `augment.py`:

```python
"""Tres aumentos escritos a mano, con sus etiquetas."""

import cv2
import numpy as np


def change_light(image, factor):
    """Multiplica el brillo. La caja no cambia: nada se mueve."""
    hue, saturation, value = cv2.split(cv2.cvtColor(image, cv2.COLOR_BGR2HSV))
    # float evita que 200 * 2 dé 144: un uint8 vuelve a empezar después de 255.
    value = np.clip(value * float(factor), 0, 255).astype(np.uint8)
    return cv2.cvtColor(cv2.merge((hue, saturation, value)), cv2.COLOR_HSV2BGR)


def flip(image, labels):
    """Refleja la foto como en un espejo. El centro de cada caja pasa al otro lado."""
    return image[:, ::-1].copy(), [(name, (1 - cx, cy, w, h)) for name, (cx, cy, w, h) in labels]


def mosaic(photos):
    """Une cuatro (foto, etiquetas) del mismo tamaño. Cada caja se encoge a la mitad y se mueve a su cuadrante."""
    images = [image for image, _ in photos]
    result = np.vstack((np.hstack(images[:2]), np.hstack(images[2:])))
    labels = [
        (name, ((cx + index % 2) / 2, (cy + index // 2) / 2, w / 2, h / 2))
        for index, (_, items) in enumerate(photos)
        for name, (cx, cy, w, h) in items
    ]
    return result, labels
```

- `image[:, ::-1]` recorre las columnas al revés: es el espejo.
- `index % 2` vale 0 en las fotos de la izquierda y 1 en las de la derecha. `index // 2` vale 0 arriba y 1 abajo.

## Paso 2: Probarlos con números que puedes calcular

Crea `test_augment.py`:

```python
"""Pruebas de augment.py con una foto de 4 x 4."""

import numpy as np

from augment import change_light, flip, mosaic

photo = np.full((4, 4, 3), 100, np.uint8)
photo[:, 0] = 200  # columna izquierda más clara
labels = [("taza", (0.25, 0.5, 0.5, 1.0))]

assert change_light(photo, 0.5)[0, 3].tolist() == [50, 50, 50]
assert change_light(photo, 2)[0, 0].tolist() == [255, 255, 255], "el brillo no pasa de 255"

flipped, moved = flip(photo, labels)
assert flipped[0, 3, 0] == 200 and flipped[0, 0, 0] == 100
assert moved == [("taza", (0.75, 0.5, 0.5, 1.0))]
assert flip(*flip(photo, labels))[1] == labels, "dos reflejos devuelven la original"

big, boxes = mosaic([(photo, []), (photo, []), (photo, []), (photo, labels)])
assert big.shape == (8, 8, 3)
assert boxes == [("taza", (0.625, 0.75, 0.25, 0.5))], "la cuarta foto va abajo a la derecha"
print("augment.py: todas las pruebas pasan")
```

```bash
cd ~/code/vision
uv run python test_augment.py
# augment.py: todas las pruebas pasan
```

Ahora quita `float( )` de `change_light`, para que quede `value * factor`, y repite. Falla con `el brillo no pasa de 255`: sin decimales,
200 × 2 da 144 y una zona clara se vuelve oscura. **Déjalo como estaba** antes de seguir.

## Paso 3: Verlos en tus fotos

Crea `see_augment.py`:

```python
"""Aplica los aumentos a cuatro fotos de train y dibuja las cajas para comprobarlas."""

from pathlib import Path

import cv2

from augment import change_light, flip, mosaic
from classifier import read_classes
from geometry import yolo_to_xyxy
from yolo_export import parse_line

FOLDER = Path("datasets/v1")
OUTPUT = Path("output/augment")


def read_photo(path):
    """Lee una foto, la lleva a 640 x 480 y trae sus etiquetas."""
    lines = (FOLDER / "labels/train" / f"{path.stem}.txt").read_text(encoding="utf-8").splitlines()
    # Las etiquetas son proporciones: siguen valiendo aunque la foto cambie de tamaño.
    return cv2.resize(cv2.imread(str(path)), (640, 480)), [parse_line(line, read_classes()) for line in lines]


def save(name, image, labels):
    image = image.copy()
    height, width = image.shape[:2]
    for _, box in labels:
        x1, y1, x2, y2 = (round(value) for value in yolo_to_xyxy(box, width, height))
        cv2.rectangle(image, (x1, y1), (x2, y2), (255, 166, 88), 3)
    cv2.imwrite(str(OUTPUT / f"{name}.jpg"), image)
    print(f"{name}: {len(labels)} cajas")


OUTPUT.mkdir(parents=True, exist_ok=True)
photos = [read_photo(path) for path in sorted((FOLDER / "images/train").glob("*.jpg"))[:4]]
image, labels = photos[0]
save("original", image, labels)
save("dark", change_light(image, 0.2), labels)
save("flip", *flip(image, labels))
save("mosaic", *mosaic(photos))
```

```bash
cd ~/code/vision
uv run python see_augment.py
# original: 2 cajas
# dark: 2 cajas
# flip: 2 cajas
# mosaic: 9 cajas
explorer.exe output\\augment   # Windows con WSL2
xdg-open output/augment        # Linux
```

Tus cantidades son otras. **Verifica** en las cuatro imágenes que cada caja rodea su objeto.

Mira `dark.jpg`: tiene el 20 % de la luz, lo más oscuro que produce `hsv_v=0.8`. ¿Todavía distingues los objetos? Si tú no puedes, la
red tampoco aprenderá nada útil de esa foto, y necesitas un valor menor.

## Paso 4: Decidir qué admite tu dominio

Copia la tabla en un papel y complétala para **tus** clases:

| Aumento | ¿Podría llegarme una foto así? | ¿Cambia la clase del objeto? | ¿Lo uso? |
|---|---|---|:--:|
| Más oscura | | | |
| Espejo | | | |
| Cabeza abajo | | | |
| Otro tono de color | | | |
| Girada 15 grados | | | |

Un aumento sirve si la primera respuesta es sí y la segunda, no. De aquí salen los experimentos de la práctica 02 y una línea del informe.

## Paso 5: Guardar tu trabajo

```bash
cd ~/code/vision
git add augment.py test_augment.py see_augment.py
git commit -m "feat: add hand-written augmentations"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] `test_augment.py` pasa
- [ ] Vi las cuatro imágenes con las cajas en su sitio
- [ ] Tengo un aumento que mi dominio admite y uno que no, con su razón

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `el brillo no pasa de 255` | Falta `float(factor)` | Vuelve al paso 1 |
| Las cajas del espejo están en el lado original | Usaste `cx` en vez de `1 - cx` | Revisa `flip` |
| `ValueError: not enough values` o faltan imágenes en el mosaico | Hay menos de cuatro fotos en train | Revisa `datasets/v1/images/train` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Decidir sin engañarte](../1-teoria/05-decidir-sin-enganarte.md) | [Práctica 02 — Lanzar los experimentos](02-lanzar-los-experimentos.md) |
