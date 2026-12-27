# Práctica 02 — Asignar casillas

> Antes de entrenar un detector hay que saber a quién corregir. Primero en papel, después en código.

**Tiempo estimado**: 45 min

## 🎯 Qué vas a conseguir

- La asignación del ejemplo, hecha a mano
- `assignment.py`, que asigna casillas y mide cajas
- `test_assignment.py`, que comprueba tu cuenta

## 📋 Antes de empezar

- Termina la [práctica 01](01-recorrer-la-red.md)
- Lee [Quién responde por cada objeto](../1-teoria/03-quien-responde-por-cada-objeto.md) y [La pérdida de un detector](../1-teoria/04-la-perdida-de-un-detector.md)

## Paso 1: Resolverlo en papel

**Por qué**: el programa hará esto miles de veces. Conviene que sepas reconocer un resultado equivocado.

Dibuja una cuadrícula de 4 × 4 con casillas de 8 píxeles. Los centros quedan en 4, 12, 20 y 28. Sobre ella dibuja dos objetos:

| Objeto | Caja |
|---|---|
| 0 | 0, 0, 24, 24 |
| 1 | 16, 16, 32, 32 |

Escribe en cada casilla el número del objeto por el que responde, o −1 si es fondo. Si dos la quieren, gana el más pequeño.

**Verifica**: por filas, `0 0 0 −1`, `0 0 0 −1`, `0 0 1 1` y `−1 −1 1 1`.

## Paso 2: Escribir la regla

Crea `assignment.py`:

```python
"""Decide qué casilla responde por cada objeto y cuánto se equivoca. El mini-detector importa este módulo."""

import torch


def cell_centers(grid, stride):
    """Centro de cada casilla, en píxeles, fila por fila. Forma (grid * grid, 2)."""
    line = (torch.arange(grid) + 0.5) * stride
    y, x = torch.meshgrid(line, line, indexing="ij")
    return torch.stack([x.flatten(), y.flatten()], dim=1)


def assign(centers, boxes, topk=9):
    """Para cada casilla, la posición del objeto por el que responde, o -1 si es fondo.

    Un objeto recibe las topk casillas más cercanas a su centro, entre las que caen dentro de su caja.
    """
    owner = torch.full((len(centers),), -1)
    areas = (boxes[:, 2] - boxes[:, 0]) * (boxes[:, 3] - boxes[:, 1])
    # De mayor a menor: si dos objetos piden la misma casilla, se la queda el más pequeño.
    for index in areas.argsort(descending=True).tolist():
        x1, y1, x2, y2 = boxes[index]
        x, y = centers.T
        inside = ((x > x1) & (x < x2) & (y > y1) & (y < y2)).nonzero().flatten()
        middle = torch.stack([(x1 + x2) / 2, (y1 + y2) / 2])
        distance = (centers[inside] - middle).square().sum(dim=1)
        owner[inside[distance.argsort()[:topk]]] = index
    return owner


def pair_iou(first, second):
    """IoU de cada fila de first con la misma fila de second. A diferencia de NumPy, conserva el gradiente."""
    corner = torch.maximum(first[:, :2], second[:, :2])
    opposite = torch.minimum(first[:, 2:], second[:, 2:])
    shared = (opposite - corner).clamp(min=0).prod(dim=1)
    area_first = (first[:, 2:] - first[:, :2]).prod(dim=1)
    area_second = (second[:, 2:] - second[:, :2]).prod(dim=1)
    return shared / (area_first + area_second - shared)
```

- `cell_centers` recorre la cuadrícula fila por fila, igual que la salida de la red.
- `nonzero().flatten()` convierte una lista de verdadero y falso en las posiciones verdaderas.
- `argsort()[:topk]` da las posiciones de las distancias menores.
- `pair_iou` es tu `iou` de la semana 04, escrito con PyTorch. Hace falta porque el entrenamiento necesita el gradiente, y NumPy no lo
  calcula.

## Paso 3: Comprobar la cuenta

Crea `test_assignment.py`:

```python
"""Pruebas de assignment.py. Si algo falla, Python muestra la línea exacta."""

import torch

from assignment import assign, cell_centers, pair_iou

centers = cell_centers(4, 8)
assert centers.shape == (16, 2)
assert centers[0].tolist() == [4, 4] and centers[1].tolist() == [12, 4] and centers[4].tolist() == [4, 12]

# El ejemplo del papel: una taza grande y una pequeña encima.
boxes = torch.tensor([[0.0, 0, 24, 24], [16, 16, 32, 32]])
owner = assign(centers, boxes)
assert owner.view(4, 4).tolist() == [[0, 0, 0, -1], [0, 0, 0, -1], [0, 0, 1, 1], [-1, -1, 1, 1]]
# Con una sola casilla por objeto, responde la del centro.
assert (assign(centers, boxes[:1], topk=1) == 0).nonzero().flatten().tolist() == [5]
# Una caja que no contiene ningún centro queda sin casilla: nadie aprende ese objeto.
assert (assign(centers, torch.tensor([[5.0, 5, 11, 11]])) == -1).all()
assert (assign(centers, torch.zeros(0, 4)) == -1).all()

same = torch.tensor([[0.0, 0, 10, 10]])
assert pair_iou(same, same).item() == 1
assert pair_iou(same, torch.tensor([[0.0, 0, 10, 5]])).item() == 0.5
assert pair_iou(same, torch.tensor([[20.0, 20, 30, 30]])).item() == 0

print("Todas las pruebas pasaron.")
```

```bash
cd ~/code/vision
uv run python test_assignment.py
# Todas las pruebas pasaron.
```

**Verifica**: la primera comprobación de `owner` es la cuadrícula de tu papel.

## Paso 4: Romperlo a propósito

**Por qué**: el orden de los objetos parece un detalle y no lo es.

En `assign`, cambia `descending=True` por `descending=False` y ejecuta la prueba. Falla: ahora la casilla compartida se la queda el
objeto grande. En una foto real, una taza delante de un cuaderno perdería casillas. **Deshaz el cambio** y repite hasta ver el
mensaje correcto.

## Paso 5: Guardar tu trabajo

```bash
cd ~/code/vision
git add assignment.py test_assignment.py
git commit -m "feat: assign grid cells to objects"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Mi cuadrícula en papel coincide con el programa
- [ ] Explico qué le pasa a un objeto que no contiene ningún centro
- [ ] Vi fallar la prueba y sé por qué

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| La cuadrícula sale girada | `x` e `y` cambiados en `meshgrid` | Revisa `indexing="ij"` y el orden de `stack` |
| `AssertionError` en `pair_iou` | Falta `clamp(min=0)` | Sin él, dos cajas separadas dan un área falsa |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 01 — Recorrer la red](01-recorrer-la-red.md) | [Práctica 03 — Un mini-detector](03-un-mini-detector.md) |
