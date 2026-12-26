# Práctica 04 — Elegir un umbral

> Una tabla, dos costos y una suma. Así se justifica un umbral.

**Tiempo estimado**: 1 h

## 🎯 Qué vas a conseguir

- `thresholds.py`, que cuenta los errores de cada umbral
- El umbral más barato para tu dominio, calculado a mano

## 📋 Antes de empezar

- Termina la [práctica 03](03-fotos-dificiles.md) y lee [Elegir el umbral](../1-teoria/04-elegir-el-umbral.md)
- Escribe **ahora**, antes de ver la tabla, cuánto cuesta un falso y cuánto un omitido en tu dominio

## Paso 1: Contar con cada umbral

**Por qué**: para comparar umbrales hacen falta los conteos de todos, no solo los de 0,25.

Crea `thresholds.py`:

```python
"""Cuenta aciertos, falsos y omitidos con cada umbral de confianza.

Uso:
    uv run python thresholds.py models/v1.pt datasets/hard
"""

import sys
from pathlib import Path

from metrics import match_photo, precision_recall
from predictions import read_detections, read_truths

THRESHOLDS = [step / 20 for step in range(1, 20)]


def count_at(detections, truths, threshold):
    """Devuelve (aciertos, falsos, omitidos) si solo cuentan las detecciones desde ese umbral."""
    hits = false = missed = 0
    for photo, objects in truths.items():
        kept = [item for item in detections[photo] if item[1] >= threshold]
        found = sum(index is not None for index in match_photo(kept, objects))
        hits += found
        false += len(kept) - found
        missed += len(objects) - found
    return hits, false, missed


def main():
    if len(sys.argv) != 3:
        raise SystemExit("Uso: thresholds.py PESOS CARPETA_DEL_DATASET")
    folder = Path(sys.argv[2])
    truths, detections = read_truths(folder), read_detections(sys.argv[1], folder)
    print("umbral aciertos falsos omitidos precisión recall   F1")
    for threshold in THRESHOLDS:
        hits, false, missed = count_at(detections, truths, threshold)
        precision, recall = precision_recall(hits, false, missed)
        f1 = 2 * hits / (2 * hits + false + missed)
        print(f"{threshold:>6.2f} {hits:>8} {false:>6} {missed:>8} {precision:>9.2f} {recall:>6.2f} {f1:>4.2f}")


if __name__ == "__main__":
    main()
```

El modelo se ejecuta **una vez**. Después `count_at` filtra las mismas detecciones con cada umbral: por eso es rápido.

```bash
cd ~/code/vision
uv run python thresholds.py models/v1.pt datasets/hard
```

```text
umbral aciertos falsos omitidos precisión recall   F1
  0.05       24     44       13      0.35   0.65 0.46
  0.10       22     24       15      0.48   0.59 0.53
  0.15       21     18       16      0.54   0.57 0.55
  0.20       19     11       18      0.63   0.51 0.57
  0.25       18      8       19      0.69   0.49 0.57
  0.30       16      6       21      0.73   0.43 0.54
  0.35       13      4       24      0.76   0.35 0.48
  0.40       13      1       24      0.93   0.35 0.51
  0.45       13      1       24      0.93   0.35 0.51
  0.50       11      1       26      0.92   0.30 0.45
  0.55        9      1       28      0.90   0.24 0.38
  0.60        9      0       28      1.00   0.24 0.39
...
```

**Verifica**: en cada fila, aciertos más omitidos da siempre lo mismo. En el ejemplo, 37: los objetos de val.

## Paso 2: Leer la tabla

Responde con tus números:

- ¿Desde qué umbral desaparecen los falsos? ¿Cuántos objetos pierdes ahí?
- ¿Hay filas vecinas iguales? Entre 0,40 y 0,45 del ejemplo no cambia nada: ninguna detección tiene esa confianza.
- ¿La precisión sube siempre? En el ejemplo baja un poco de 0,45 a 0,55, porque se pierden aciertos y el falso sigue ahí.

## Paso 3: Calcular el costo

Copia en papel cinco filas de tu tabla y calcula el costo con **tus** números. Con costo 1 para un falso y 3 para un
omitido, el ejemplo da:

| Umbral | Cuenta | Costo |
|:--:|---|:--:|
| 0,10 | 24 × 1 + 15 × 3 | 69 |
| 0,20 | 11 × 1 + 18 × 3 | **65** |
| 0,25 | 8 × 1 + 19 × 3 | **65** |
| 0,30 | 6 × 1 + 21 × 3 | 69 |
| 0,45 | 1 × 1 + 24 × 3 | 73 |

Empatan 0,20 y 0,25. Con dos opciones no hay una en el medio: en el proyecto, el programa toma la mayor.

## Paso 4: Repetir con val normal

```bash
cd ~/code/vision
uv run python thresholds.py models/v1.pt datasets/v1
```

En los dibujos no hay ningún error entre 0,05 y 0,90, y con 0,95 se pierden 12 objetos. Con fotos reales verás algo más parecido
a la primera tabla.

Compara los dos umbrales más baratos. Si son muy distintos, el umbral que elijas depende de la luz: anótalo para el informe.

## Paso 5: Guardar tu trabajo

```bash
cd ~/code/vision
git add thresholds.py
git commit -m "feat: count errors for each threshold"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Escribí mis costos antes de ver la tabla
- [ ] Calculé a mano el umbral más barato
- [ ] Sé si cambia entre `v1` y `hard`

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| Aciertos más omitidos no es constante | Error al copiar `count_at` | Los omitidos se restan de `objects`, no de `kept` |
| `ZeroDivisionError` en `f1` | Val no tiene objetos | Revisa la carpeta `labels/val` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 03 — Fotos difíciles](03-fotos-dificiles.md) | [Proyecto — Informe de errores](../3-proyecto/README.md) |
