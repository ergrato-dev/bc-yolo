# Semana 08 — Arquitectura de YOLO

> Llevas siete semanas usando una caja negra. Esta semana la abres, construyes una pequeña y decides qué tamaño necesitas.

## 🎯 Objetivos de la Semana

Al terminar eres capaz de:

- Señalar el backbone, el cuello y la cabeza de un detector, y decir qué hace cada uno
- Asignar casillas a objetos y calcular la pérdida de clase y de caja
- Construir y entrenar un detector pequeño en PyTorch
- Elegir entre nano y small con notas, errores y velocidad medidos por ti

## 📋 Prerrequisitos

- La [Semana 07](../week-07-metricas_y_analisis_de_errores/README.md) terminada: `check_week.py 07` en 14/14
- `models/v1.pt`, `datasets/v1` y `datasets/hard` en tu equipo
- El cuaderno de Colab de la semana 06, si entrenaste allí

## 📝 Contenidos

### Teoría

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Las tres partes de YOLO](1-teoria/01-las-tres-partes.md) | 25 min |
| 02 | [Los bloques](1-teoria/02-los-bloques.md) | 25 min |
| 03 | [Quién responde por cada objeto](1-teoria/03-quien-responde-por-cada-objeto.md) | 25 min |
| 04 | [La pérdida de un detector](1-teoria/04-la-perdida-de-un-detector.md) | 25 min |
| 05 | [Nano o small](1-teoria/05-nano-o-small.md) | 20 min |

### Prácticas

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Recorrer la red](2-practicas/01-recorrer-la-red.md) | 45 min |
| 02 | [Asignar casillas](2-practicas/02-asignar-casillas.md) | 45 min |
| 03 | [Un mini-detector](2-practicas/03-un-mini-detector.md) | 1 h 30 min |
| 04 | [Medir la velocidad](2-practicas/04-medir-la-velocidad.md) | 30 min |

### Proyecto

[Nano contra small](3-proyecto/README.md): los dos modelos en las mismas condiciones y una decisión con razones.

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

- **Deja small entrenando mientras haces las prácticas 02 y 03**: el paso 3 del proyecto solo necesita la práctica 01. No midas
  velocidad a la vez en el mismo equipo.
- **Imprime las formas** cuando una red falle: casi todos los errores son un tamaño que no coincide.
- **Escribe tu límite de tiempo antes de medir**: después es fácil acomodarlo al modelo que te gusta.

## 📌 Entregables

- `architecture.py`, `assignment.py`, `test_assignment.py`, `mini_detector.py` y `latency.py`
- `train.py` con `--base` y `compare.py` completo
- `model_small.json`, `metrics_small.json`, `metrics_small_hard.json`, `comparison.json` y `model_report.md`
- La [rúbrica](rubrica-evaluacion.md) respondida antes de mirar las respuestas

## ✅ Verificación

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 08
# 13/13 comprobaciones superadas.
```

## 🔗 Navegación

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Glosario — Semana 07](../week-07-metricas_y_analisis_de_errores/5-glosario/README.md) | [Las tres partes de YOLO](1-teoria/01-las-tres-partes.md) |
