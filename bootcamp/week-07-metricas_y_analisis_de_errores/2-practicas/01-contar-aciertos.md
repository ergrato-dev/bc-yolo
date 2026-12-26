# Práctica 01 — Contar aciertos

> Primero en papel, después en código. Si los dos coinciden, entiendes la regla.

**Tiempo estimado**: 45 min

## 🎯 Qué vas a conseguir

- El conteo del ejemplo, hecho a mano
- `metrics.py`, que empareja detecciones con objetos
- `test_metrics.py`, que comprueba tu cuenta

## 📋 Antes de empezar

- La semana 06 terminada: `check_week.py 06` en 15/15
- Lee [Qué es un acierto](../1-teoria/01-que-es-un-acierto.md) y [Precisión y recall](../1-teoria/02-precision-y-recall.md)

## Paso 1: Resolverlo en papel

**Por qué**: si solo ejecutas el programa, no sabrás si se equivoca.

Las cajas son `x1, y1, x2, y2`, en píxeles:

| Objeto real | Caja |
|---|---|
| taza | 0, 0, 10, 10 |
| taza | 20, 0, 30, 10 |
| cuaderno | 50, 50, 90, 90 |

| Detección | Confianza | Caja |
|---|:--:|---|
| taza | 0,9 | 0, 0, 10, 10 |
| taza | 0,8 | 1, 0, 11, 10 |
| cuaderno | 0,7 | 50, 50, 90, 70 |
| taza | 0,6 | 60, 60, 80, 80 |

Es el ejemplo de la teoría 01. Tápala y calcula el IoU de cada detección con el objeto más cercano. Decide después si es
acierto o falso, y escribe la precisión y el recall.

**Verifica**: precisión 0,50 y recall 0,67.

## Paso 2: Escribir la regla

**Por qué**: con cien fotos no puedes contar a mano. Este módulo lo usan todos los programas de la semana.

Crea `metrics.py` en `~/code/vision`:

```python
"""Precisión, recall y AP de un detector. Los demás programas importan este módulo.

Una caja es (clase, (x1, y1, x2, y2)). Una detección es (clase, confianza, (x1, y1, x2, y2)).
"""

import numpy as np

from boxes import iou_matrix


def match_photo(detections, truths, min_iou=0.5):
    """Dice, para cada detección, la posición del objeto real que acierta, o None si es falsa.

    Las detecciones eligen de mayor a menor confianza y cada objeto se usa una sola vez.
    """
    if not detections or not truths:
        return [None] * len(detections)
    table = iou_matrix([box for _, _, box in detections], [box for _, box in truths])
    result, used = [None] * len(detections), set()
    for i in sorted(range(len(detections)), key=lambda i: -detections[i][1]):
        free = [
            j for j, (name, _) in enumerate(truths)
            if j not in used and name == detections[i][0] and table[i, j] >= min_iou
        ]
        if free:
            result[i] = max(free, key=lambda j: table[i, j])
            used.add(result[i])
    return result


def precision_recall(hits, false, missed):
    """Precisión y recall a partir de los tres conteos. Sin detecciones, la precisión es 0."""
    precision = hits / (hits + false) if hits + false else 0.0
    recall = hits / (hits + missed) if hits + missed else 0.0
    return precision, recall
```

Dos detalles:

- `iou_matrix` es la función que escribiste en la semana 04.
- `used` guarda los objetos ya tomados. Sin él, una taza repetida contaría como dos aciertos.

## Paso 3: Comprobar la cuenta

Crea `test_metrics.py`:

```python
"""Pruebas de metrics.py. Si algo falla, Python muestra la línea exacta."""

from metrics import match_photo, precision_recall

truths = [
    ("taza", (0, 0, 10, 10)),
    ("taza", (20, 0, 30, 10)),
    ("cuaderno", (50, 50, 90, 90)),
]
detections = [
    ("taza", 0.9, (0, 0, 10, 10)),
    ("taza", 0.8, (1, 0, 11, 10)),
    ("cuaderno", 0.7, (50, 50, 90, 70)),
    ("taza", 0.6, (60, 60, 80, 80)),
]

# La segunda taza repite la primera y la cuarta caja cae sobre un cuaderno.
assert match_photo(detections, truths) == [0, None, 2, None]
# Con más exigencia, el cuaderno a medias deja de ser un acierto.
assert match_photo(detections, truths, 0.55) == [0, None, None, None]
# Gana la confianza, no el orden de la lista.
assert match_photo(detections[1::-1], truths) == [None, 0]
assert match_photo([], truths) == []

assert precision_recall(2, 2, 1) == (0.5, 2 / 3)
assert precision_recall(0, 0, 3) == (0.0, 0.0)

print("Todas las pruebas pasaron.")
```

```bash
cd ~/code/vision
uv run python test_metrics.py
# Todas las pruebas pasaron.
```

**Verifica**: `[0, None, 2, None]` dice lo mismo que tu papel. La primera detección acierta el objeto 0, la tercera el objeto
2, y las otras dos son falsas. El objeto 1 no aparece: es el omitido.

## Paso 4: Romperlo a propósito

**Por qué**: una prueba que nunca falla no demuestra nada.

En `metrics.py`, borra `j not in used and ` y ejecuta otra vez la prueba. Falla con `AssertionError` en la primera
comprobación: la taza repetida ahora cuenta como acierto. **Deshaz el cambio** y repite hasta ver el mensaje correcto.

## Paso 5: Guardar tu trabajo

```bash
cd ~/code/vision
git add metrics.py test_metrics.py
git commit -m "feat: match detections with labels"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Mi cuenta en papel coincide con el programa
- [ ] Vi fallar la prueba y sé por qué
- [ ] Explico qué significa cada `None`

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `No module named 'boxes'` | Falta `boxes.py` de la semana 04 | Termina ese proyecto antes de seguir |
| `AssertionError` sin haber cambiado nada | Un error al copiar | Python muestra la línea: compárala con la guía |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Leer los errores](../1-teoria/05-leer-los-errores.md) | [Práctica 02 — La curva y el AP](02-la-curva-y-el-ap.md) |
