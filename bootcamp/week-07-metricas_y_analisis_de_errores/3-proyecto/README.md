# Proyecto — Informe de errores

> Un programa que dice qué falla, dónde y cuánto cuesta. Con eso decides qué mejorar, sin adivinar.

**Tiempo estimado**: 3 h 15 min

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Un programa, `evaluate.py`, que mide un modelo por clase, elige el umbral según tus costos y deja la lista de errores con sus
fotos. Con esa lista escribes un plan de mejora.

## 📦 Qué añade esta semana

| Archivo | Qué es | Quién lo usa después |
|---|---|---|
| `metrics.py` y `predictions.py` | Emparejan, cuentan y calculan el AP | `evaluate.py` |
| `evaluate.py` | Evalúa cualquier modelo en val | Semana 08: comparar nano y small |
| `metrics_v1.json` | Notas, umbral y errores del modelo v1 | Semana 09: comparación con el modelo v2 |
| `error_report.md` | Causas y plan | Semana 10: mejorar los datos |

## ✅ Requisitos verificables

- metrics.py pasa sus pruebas
- Tu mAP50 del modelo v1 queda a menos de 0,05 del de Ultralytics
- datasets/hard tiene las fotos y las etiquetas de val, más oscuras
- count_at cuenta aciertos, falsos y omitidos
- evaluate.py no tiene TODO pendientes
- ap_table calcula el AP de cada clase
- choose_threshold elige el umbral más barato y resuelve los empates
- classify_false distingue los cuatro tipos de detección falsa
- find_errors anota cada falso y cada omitido
- metrics_v1.json evalúa tu modelo v1 con tu dataset v1
- metrics_hard.json evalúa el mismo modelo y los mismos costos en datasets/hard
- Las cuentas cuadran: cada objeto y cada error aparece una vez
- Git guarda las métricas y el informe, no las fotos con errores
- error_report.md no tiene ningún PENDIENTE

## 🚦 Paso a paso

### Paso 1: Copiar los archivos iniciales

```bash
cd ~/code/vision
STARTER=~/code/bc-yolo/bootcamp/week-07-metricas_y_analisis_de_errores/3-proyecto/starter
cp "$STARTER/evaluate.py" "$STARTER/error_report.md" .
```

Necesitas `metrics.py`, `predictions.py`, `thresholds.py` y `datasets/hard` de las prácticas.

### Paso 2: Completar el código

En orden, borrando cada `raise NotImplementedError`:

| TODO | Función | Te ayuda |
|:--:|---|---|
| 1 | `ap_table` | `class_ap(detections, truths, name, level)` da el AP de una clase con una exigencia |
| 2 | `choose_threshold` | `counts.items()` da cada umbral con sus tres conteos. Es la cuenta de la práctica 04 |
| 3 | `classify_false` | `max(..., default=0.0)` evita el error cuando no hay objetos |
| 4 | `find_errors` | `zip(kept, matches)` une cada detección con su pareja; `enumerate(objects)` da la posición |

Prueba los TODO 2 y 3 sin el modelo:

```bash
cd ~/code/vision
uv run python -c "
from evaluate import choose_threshold, classify_false
counts = {0.1: (9, 8, 1), 0.3: (8, 3, 2), 0.5: (6, 0, 4)}
print(choose_threshold(counts, 1, 1), choose_threshold(counts, 1, 4))
truths = [('taza', (0, 0, 10, 10)), ('cuaderno', (50, 0, 60, 10))]
print(classify_false(('taza', 0.9, (5, 0, 15, 10)), truths))
print(classify_false(('taza', 0.9, (50, 0, 60, 9)), truths))
"
# 0.5 0.3
# ubicación
# clase
```

### Paso 3: Evaluar

**Por qué dos veces**: `v1` dice cómo está el modelo; `hard`, qué se rompe primero.

Cambia el 1 y el 3 por **tus** costos de la práctica 04, y usa los mismos en las dos órdenes:

```bash
cd ~/code/vision
uv run python evaluate.py --data v1 --cost-false 1 --cost-missed 3
uv run python evaluate.py --data hard --cost-false 1 --cost-missed 3
```

La segunda, en el proyecto de prueba:

```text
cinta métrica    objetos  16  AP50 0.607  AP50-95 0.535
cuaderno         objetos   7  AP50 0.856  AP50-95 0.831
taza             objetos  14  AP50 1.000  AP50-95 0.922
umbral 0.25: aciertos 18, falsos 8, omitidos 19
errores: {'omitido': 19, 'clase': 4, 'fondo': 3, 'ubicación': 1}
```

**Verifica**: los AP son los que dio `score.py`, y aciertos más omitidos suman tus objetos de val.

> Con los dibujos, `v1` no tiene errores. Si te pasa con tus fotos, tu val es demasiado fácil: dilo en el informe y analiza los
> errores de `hard`.

### Paso 4: Mirar los errores

```bash
cd ~/code/vision
explorer.exe output\\errors   # Windows con WSL2
xdg-open output/errors       # Linux con escritorio
```

En rojo, lo omitido; en amarillo, las detecciones falsas. El número es la posición del error en la lista `errors` del JSON:
el 1 es el primero.

Mira **todas** las fotos con errores. Por cada una anota la causa que ves: poca luz, tapado, pequeño, parecido a otra cosa o
**etiqueta equivocada**. En la prueba, los errores 7 y 8 eran dos tazas que el modelo detectó bien y a las que además llamó
cuaderno: un caso de clases que se confunden con poca luz.

### Paso 5: Escribir el informe

Completa `error_report.md`. Los números están en `metrics_v1.json` y `metrics_hard.json`. Si un tipo no apareció, escribe 0 y
un guion en las otras columnas.

El plan final es lo más importante. Compara:

- **No sirve**: "conseguir más fotos".
- **Sirve**: "20 fotos de cintas con poca luz, en dos sesiones nuevas. Ataca 15 de los 19 omitidos".

### Paso 6: Comprobar y guardar

```bash
cd ~/code/vision
git add evaluate.py error_report.md metrics_v1.json metrics_hard.json
git commit -m "feat: evaluate model v1 and analyze its errors"
git status --short
```

La última orden no imprime nada.

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 07
# ...
# 14/14 comprobaciones superadas.
```

## 🎨 Criterios de calidad

- Los costos se explican con una situación de tu dominio.
- Cada causa cita una foto.
- El plan dice cuántos errores ataca cada cambio.

## 💡 Adaptación a tu dominio

| Si en tu dominio... | Entonces |
|---|---|
| Solo importa contar | Decide con AP50. Una caja algo corrida no cambia el conteo |
| Importa medir el tamaño | Mira AP50-95 y los errores de ubicación |
| Una clase es mucho más grave | Escríbelo en el informe: esta versión usa los mismos costos para todas |
| Los objetos están muy juntos | Busca omitidos vecinos: NMS pudo borrar uno, como en la semana 04 |

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| El umbral sale 0.05 | El omitido cuesta demasiado, o el modelo tiene poca confianza | Revisa la proporción de los costos |
| Todos los falsos son "fondo" | Comparaste clases con cajas mal ordenadas | La detección es `(clase, confianza, caja)` y el objeto, `(clase, caja)` |
| La huella de `hard` no coincide | Ejecutaste `make_hard.py` después de evaluar | Evalúa otra vez |
| Las cuentas no cuadran | `find_errors` olvida los omitidos de fotos sin detecciones | El ciclo de los objetos va fuera del ciclo de las detecciones |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 04 — Elegir un umbral](../2-practicas/04-elegir-un-umbral.md) | [Rúbrica de evaluación — Semana 07](../rubrica-evaluacion.md) |
