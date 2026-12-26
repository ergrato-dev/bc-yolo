# Semana 07 — Métricas y análisis de errores

> Tu modelo ya tiene una nota. Esta semana aprendes a calcularla, a desconfiar de ella y a convertir sus errores en un plan.

## 🎯 Objetivos de la Semana

Al terminar eres capaz de:

- Contar aciertos, falsos y omitidos con una regla exacta
- Calcular a mano precisión, recall y AP, y explicar el mAP
- Elegir un umbral según lo que cuesta cada error
- Clasificar los errores de un modelo y proponer qué mejorar primero

## 📋 Prerrequisitos

- La [Semana 06](../week-06-transfer_learning_y_primer_entrenamiento/README.md) terminada: `check_week.py 06` en 15/15
- `models/v1.pt` y `datasets/v1` en tu equipo
- `boxes.py` de la semana 04

No hace falta GPU: esta semana no se entrena.

## 📝 Contenidos

### Teoría

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Qué es un acierto](1-teoria/01-que-es-un-acierto.md) | 20 min |
| 02 | [Precisión y recall](1-teoria/02-precision-y-recall.md) | 20 min |
| 03 | [La curva y el AP](1-teoria/03-la-curva-y-el-ap.md) | 30 min |
| 04 | [Elegir el umbral](1-teoria/04-elegir-el-umbral.md) | 20 min |
| 05 | [Leer los errores](1-teoria/05-leer-los-errores.md) | 30 min |

### Prácticas

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Contar aciertos](2-practicas/01-contar-aciertos.md) | 45 min |
| 02 | [La curva y el AP](2-practicas/02-la-curva-y-el-ap.md) | 1 h 15 min |
| 03 | [Fotos difíciles](2-practicas/03-fotos-dificiles.md) | 30 min |
| 04 | [Elegir un umbral](2-practicas/04-elegir-un-umbral.md) | 1 h |

### Proyecto

[Informe de errores](3-proyecto/README.md): qué falla tu modelo v1, cuánto cuesta y qué cambiarías primero.

## ⏱️ Distribución del Tiempo (10 horas)

| Actividad | Horas |
|---|:--:|
| Teoría | 2 |
| Prácticas | 3,5 |
| Proyecto | 3,25 |
| Repaso de errores | 0,75 |
| Autoevaluación con la rúbrica | 0,5 |
| **Total** | **10** |

## 🎩 Trucos y atajos

- **Comprueba la suma**: aciertos más omitidos siempre da los objetos reales. Si no, hay un error en el código.
- **Mira la tabla por clase antes que el mAP**: el promedio esconde la clase que falla.
- **Escribe los costos primero**: después de ver la tabla es fácil engañarse.

## 📌 Entregables

- `metrics.py`, `test_metrics.py`, `predictions.py`, `score.py`, `make_hard.py` y `thresholds.py`
- `evaluate.py` completo
- `metrics_v1.json`, `metrics_hard.json` y `error_report.md`
- La [rúbrica](rubrica-evaluacion.md) respondida antes de mirar las respuestas

## ✅ Verificación

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 07
# 14/14 comprobaciones superadas.
```

## 🔗 Navegación

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Glosario — Semana 06](../week-06-transfer_learning_y_primer_entrenamiento/5-glosario/README.md) | [Qué es un acierto](1-teoria/01-que-es-un-acierto.md) |
