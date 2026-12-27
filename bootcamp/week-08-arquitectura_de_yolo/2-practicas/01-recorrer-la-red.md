# Práctica 01 — Recorrer la red

> La teoría dice que hay tres partes. Vas a verlas en tu propio modelo, capa por capa.

**Tiempo estimado**: 45 min

## 🎯 Qué vas a conseguir

- `architecture.py`, que muestra cada capa de un detector
- La comparación de tamaño entre nano y small
- `models/yolo26s.pt`, que usas en el proyecto

## 📋 Antes de empezar

- La semana 07 terminada: `check_week.py 07` en 14/14
- Lee [Las tres partes de YOLO](../1-teoria/01-las-tres-partes.md) y [Los bloques](../1-teoria/02-los-bloques.md)

## Paso 1: Escuchar cada capa

**Por qué**: la red solo entrega el resultado final. Para ver lo que pasa en medio, PyTorch permite colgar de cada capa un
**hook** (gancho): una función que se llama sola cuando la capa termina.

Crea `architecture.py` en `~/code/vision`:

```python
"""Muestra las capas de un detector: de dónde viene cada una, qué entrega y cuántos parámetros tiene.

Uso:
    uv run python architecture.py yolo26n
    uv run python architecture.py yolo26n yolo26s
"""

import sys

import torch
from ultralytics import YOLO

PARTS = (("backbone", 0, 10), ("cuello", 11, 22), ("cabeza", 23, 23))


def load(name):
    """Devuelve la red de PyTorch de models/<name>.pt."""
    return YOLO(f"models/{name}.pt").model.eval()


def count_parameters(module):
    return sum(parameter.numel() for parameter in module.parameters())


@torch.no_grad()
def describe(network, size=640):
    """Pasa una imagen vacía y anota, por capa: número, tipo, entradas, forma de salida y parámetros."""
    rows = []

    def note(layer, _, output):
        shape = tuple(output.shape[1:]) if isinstance(output, torch.Tensor) else None
        rows.append((layer.i, type(layer).__name__, layer.f, shape, count_parameters(layer)))

    # Un hook es una función que PyTorch llama cada vez que una capa termina.
    hooks = [layer.register_forward_hook(note) for layer in network.model]
    network(torch.zeros(1, 3, size, size))
    for hook in hooks:
        hook.remove()
    return rows


def main():
    names = sys.argv[1:]
    if not names:
        raise SystemExit("Uso: architecture.py MODELO [MODELO ...]")
    for name in names:
        rows = describe(load(name))
        if len(names) == 1:
            for number, kind, source, shape, parameters in rows:
                size = " x ".join(str(side) for side in shape) if shape else "cajas y clases"
                print(f"{number:>2} {kind:<9} de {str(source):<12} {size:<16} {parameters:>9,}")
        total = sum(row[4] for row in rows)
        shares = [
            f"{part} {sum(row[4] for row in rows[first:last + 1]) / total:.0%}" for part, first, last in PARTS
        ]
        print(f"{name}: {total:,} parámetros ({', '.join(shares)})")


if __name__ == "__main__":
    main()
```

- `layer.i` es el número de la capa y `layer.f`, de dónde toma su entrada. Los dos los pone Ultralytics.
- `numel()` cuenta los números de un tensor.
- `hook.remove()` los descuelga. Si no, seguirían anotando en cada foto.
- La imagen vacía basta: las formas no dependen del contenido.

## Paso 2: Leer el recorrido

```bash
cd ~/code/vision
uv run python architecture.py yolo26n
#  0 Conv      de -1           16 x 320 x 320         464
#  1 Conv      de -1           32 x 160 x 160       4,672
#  2 C3k2      de -1           64 x 160 x 160       6,640
#  3 Conv      de -1           64 x 80 x 80        36,992
#  4 C3k2      de -1           128 x 80 x 80       26,080
#  5 Conv      de -1           128 x 40 x 40      147,712
#  6 C3k2      de -1           128 x 40 x 40       87,040
#  7 Conv      de -1           256 x 20 x 20      295,424
#  8 C3k2      de -1           256 x 20 x 20      346,112
#  9 SPPF      de -1           256 x 20 x 20      164,608
# 10 C2PSA     de -1           256 x 20 x 20      249,728
# 11 Upsample  de -1           256 x 40 x 40            0
# 12 Concat    de [-1, 6]      384 x 40 x 40            0
# 13 C3k2      de -1           128 x 40 x 40      119,808
# 14 Upsample  de -1           128 x 80 x 80            0
# 15 Concat    de [-1, 4]      256 x 80 x 80            0
# 16 C3k2      de -1           64 x 80 x 80        34,304
# 17 Conv      de -1           64 x 40 x 40        36,992
# 18 Concat    de [-1, 13]     192 x 40 x 40            0
# 19 C3k2      de -1           128 x 40 x 40       95,232
# 20 Conv      de -1           128 x 20 x 20      147,712
# 21 Concat    de [-1, 10]     384 x 20 x 20            0
# 22 C3k2      de -1           256 x 20 x 20      463,104
# 23 Detect    de [16, 19, 22] cajas y clases     309,656
# yolo26n: 2,572,280 parámetros (backbone 53%, cuello 35%, cabeza 12%)
```

`de -1` significa "de la capa anterior". `de [-1, 6]`, de la anterior y de la 6.

Con la teoría 01 al lado, busca y anota:

1. Las cinco capas del backbone que reducen el tamaño a la mitad.
2. Las cuatro que pegan mapas, y de qué capa del backbone o del cuello toma cada una el segundo.
3. Los tres mapas que recibe la cabeza.

**Verifica**: son las capas 0, 1, 3, 5 y 7; las capas 12, 15, 18 y 21, que toman la 6, la 4, la 13 y la 10; y los mapas de las
capas 16, 19 y 22.

## Paso 3: Comprobar una cuenta

**Por qué**: si puedes calcular una capa, la tabla deja de ser magia.

La capa 1 es un `Conv` de 16 a 32 canales, con kernel de 3 × 3. Calcula en papel sus parámetros: los pesos de la convolución sin
sesgo, más dos números por canal de salida. Compara con la tabla.

**Verifica**: 16 × 32 × 9 + 32 × 2 = 4672.

## Paso 4: Descargar small

**Por qué**: es la misma red, más ancha. En el proyecto la entrenas y decides si vale lo que cuesta.

```bash
cd ~/code/vision
curl -fL https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26s.pt -o models/yolo26s.pt
echo "646f8bc3fe0a656803d95c294f7852321748cb29d13466a1af8862e2db384a1b  models/yolo26s.pt" | sha256sum --check
# models/yolo26s.pt: OK
```

Si dice `FAILED`, bórralo con `rm models/yolo26s.pt` y descárgalo otra vez. No lo uses: un archivo de pesos puede ejecutar código.

```bash
cd ~/code/vision
uv run python architecture.py yolo26n yolo26s
# yolo26n: 2,572,280 parámetros (backbone 53%, cuello 35%, cabeza 12%)
# yolo26s: 10,009,784 parámetros (backbone 54%, cuello 36%, cabeza 10%)
```

Ahora ejecuta `uv run python architecture.py yolo26s` y compara la capa 10 con la de nano.

**Verifica**: tiene las mismas 24 capas y los mismos tamaños de mapa, pero 512 canales en lugar de 256. Al duplicar los canales,
una convolución tiene cuatro veces más pesos: el doble de entradas por el doble de salidas.

## Paso 5: Guardar tu trabajo

```bash
cd ~/code/vision
git add architecture.py
git commit -m "feat: describe detector layers"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Señalo en la tabla el backbone, el cuello y la cabeza
- [ ] Calculé a mano los parámetros de la capa 1
- [ ] Explico por qué small tiene casi cuatro veces más parámetros

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `No such file or directory: 'models/yolo26s.pt'` | Falta el paso 4 | Descárgalo. El programa espera el nombre sin `.pt` |
| `curl: (22)` | El servidor respondió con un error | Revisa la dirección y repite |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Nano o small](../1-teoria/05-nano-o-small.md) | [Práctica 02 — Asignar casillas](02-asignar-casillas.md) |
