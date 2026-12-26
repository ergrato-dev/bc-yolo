# Práctica 04 — IoU a mano

> Una función de diez líneas y las pruebas que la vigilan. En el proyecto la conviertes en un NMS completo.

**Tiempo estimado**: 45 min

## 🎯 Qué vas a conseguir

- La función `iou`, con pruebas para sus casos difíciles
- Un NMS resuelto en papel, que te sirve de guía para programarlo

## 📋 Antes de empezar

Termina la [práctica 03](03-la-salida-del-detector.md) y lee [IoU y NMS](../1-teoria/04-iou-y-nms.md). Ten
papel cuadriculado o una hoja.

## Paso 1: Calcular en papel

**Por qué**: necesitas saber la respuesta antes de confiar en el programa. Dibuja y calcula el IoU de
A = (0, 0, 10, 10) con cada una:

| Caja | Tu respuesta |
|---|:--:|
| (5, 0, 15, 10) | |
| (0, 0, 5, 5) | |
| (20, 20, 30, 30) | |
| (10, 0, 20, 10) | |

<details>
<summary>Ver respuestas</summary>

0,33, 0,25, 0 y 0. La última toca a A en un borde, y un borde no tiene área.

</details>

## Paso 2: Escribir la función

Crea `boxes.py`:

```python
"""Medidas entre cajas x1, y1, x2, y2. Los demás programas importan este módulo."""


def iou(a, b):
    """Devuelve la intersección dividida entre la unión de dos cajas, de 0 a 1."""
    width = min(a[2], b[2]) - max(a[0], b[0])
    height = min(a[3], b[3]) - max(a[1], b[1])
    # Si las cajas no se tocan, la resta da negativo: no hay intersección.
    intersection = max(width, 0) * max(height, 0)
    area_a = (a[2] - a[0]) * (a[3] - a[1])
    area_b = (b[2] - b[0]) * (b[3] - b[1])
    union = area_a + area_b - intersection
    return intersection / union if union > 0 else 0.0
```

## Paso 3: Probarla

**Por qué**: cada prueba vigila un error que ya conoces de la teoría. Crea `test_boxes.py`:

```python
"""Pruebas de boxes.py. Si algo falla, Python muestra la línea exacta."""

import math

from boxes import iou

A = (0, 0, 10, 10)

# Los dos casos extremos.
assert iou(A, A) == 1
assert iou(A, (20, 0, 30, 10)) == 0

# El ejemplo de la teoría 04: 50 de intersección y 150 de unión.
assert math.isclose(iou(A, (5, 0, 15, 10)), 50 / 150)

# Una caja dentro de otra: 25 de intersección y 100 de unión.
assert math.isclose(iou(A, (0, 0, 5, 5)), 0.25)

# Separadas en diagonal: las dos restas son negativas y su producto sería positivo.
assert iou(A, (20, 20, 30, 30)) == 0

# Tocarse en un borde no es solaparse, y el orden no importa.
assert iou(A, (10, 0, 20, 10)) == 0
assert iou(A, (5, 5, 20, 20)) == iou((5, 5, 20, 20), A)

# Una caja sin área no provoca una división entre cero.
assert iou((3, 3, 3, 3), (3, 3, 3, 3)) == 0

print("boxes.py: todas las pruebas pasan")
```

```bash
cd ~/code/vision
uv run python test_boxes.py
# boxes.py: todas las pruebas pasan
```

**Prueba el error**: cambia `max(width, 0) * max(height, 0)` por `max(width * height, 0)` y ejecuta.
Aparece `AssertionError` en la prueba de la diagonal, porque -10 × -10 da 100. Deja el código como estaba. **Una prueba
vale por el error que detecta**: en el proyecto se revisan las tuyas así, con funciones dañadas a propósito.

## Paso 4: NMS en papel

Crea `nms_by_hand.py`:

```python
from boxes import iou

# Nombre, confianza y caja: cinco propuestas para dos tazas que están juntas.
PROPOSALS = [
    ("A", 0.90, (10, 10, 60, 60)),
    ("B", 0.80, (12, 12, 62, 62)),
    ("C", 0.75, (45, 10, 95, 60)),
    ("D", 0.60, (47, 12, 97, 62)),
    ("E", 0.30, (8, 14, 58, 64)),
]

print("     " + "     ".join(name for name, _, _ in PROPOSALS))
for name, _, box in PROPOSALS:
    print(name, " ".join(f"{iou(box, other):5.2f}" for _, _, other in PROPOSALS))
```

```bash
cd ~/code/vision
uv run python nms_by_hand.py
#      A     B     C     D     E
# A  1.00  0.85  0.18  0.14  0.79
# B  0.85  1.00  0.20  0.18  0.79
# C  0.18  0.20  1.00  0.85  0.14
# D  0.14  0.18  0.85  1.00  0.12
# E  0.79  0.79  0.14  0.12  1.00
```

Esta tabla es una **matriz de IoU**: una fila y una columna por caja. Con ella, y sin programar, escribe qué
cajas quedan con umbral 0,5, con 0,1 y con 0,82. Anota también quién borra a quién.

<details>
<summary>Ver respuestas</summary>

- **0,5**: A borra a B y E. C borra a D. Quedan A y C.
- **0,1**: A borra a todas. Queda A: se perdió una taza.
- **0,82**: A borra a B y C borra a D. E tiene 0,79 con A, así que se queda. Quedan A, C y E: sobra una.

</details>

## Paso 5: Guardar tu trabajo

```bash
cd ~/code/vision
git add boxes.py test_boxes.py nms_by_hand.py
git commit -m "feat: add box IoU with tests"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Las pruebas pasan
- [ ] Vi fallar la prueba de la diagonal
- [ ] Resolví los tres umbrales en papel

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `ZeroDivisionError` | Falta el caso de unión igual a 0 | Revisa la última línea de `iou` |
| Falla la prueba de 25 / 100 | La unión suma la intersección en vez de restarla | Áreas menos intersección |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 03 — La salida del detector](03-la-salida-del-detector.md) | [Proyecto — Módulo boxes](../3-proyecto/README.md) |
