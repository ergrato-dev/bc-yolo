# Semana 10 — Mejorar los datos

> El modelo llega hasta donde llegan sus fotos. Esta semana averiguas cuáles le faltan, las consigues y mides si sirvieron.

## 🎯 Objetivos de la Semana

Al terminar eres capaz de:

- Encontrar qué le falta a tu dataset a partir de los errores del modelo
- Detectar objetos pequeños por recortes y medir su costo
- Probar un detector de vocabulario abierto y decidir si te sirve
- Elegir qué fotos etiquetar y crear una versión nueva del dataset sin contaminar val

## 📋 Prerrequisitos

- La [Semana 09](../week-09-aumento_de_datos_y_experimentos/README.md) terminada: `check_week.py 09` en 14/14
- Las fotos originales de la semana 05 en `photos/raw`, y Label Studio
- Los entrenamientos de la semana 09 en `runs`

## 📝 Contenidos

### Teoría

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Qué le falta al dataset](1-teoria/01-que-le-falta-al-dataset.md) | 25 min |
| 02 | [Objetos pequeños](1-teoria/02-objetos-pequenos.md) | 25 min |
| 03 | [Vocabulario abierto](1-teoria/03-vocabulario-abierto.md) | 25 min |
| 04 | [Active learning](1-teoria/04-active-learning.md) | 25 min |
| 05 | [Versiones y comparaciones justas](1-teoria/05-versiones-y-comparaciones-justas.md) | 20 min |

### Prácticas

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Radiografía del dataset](2-practicas/01-radiografia-del-dataset.md) | 1 h |
| 02 | [Detectar por recortes](2-practicas/02-detectar-por-recortes.md) | 1 h |
| 03 | [Buscar con palabras](2-practicas/03-buscar-con-palabras.md) | 45 min |
| 04 | [Elegir qué etiquetar](2-practicas/04-elegir-que-etiquetar.md) | 30 min |

### Proyecto

[Un dataset v2 con mejora medida](3-proyecto/README.md): fotos nuevas, val intacto y una decisión con la regla de la semana 09.

## ⏱️ Distribución del Tiempo (10 horas)

| Actividad | Horas |
|---|:--:|
| Teoría | 2 |
| Prácticas | 3,25 |
| Proyecto | 3 |
| Repaso de errores | 1 |
| Autoevaluación con la rúbrica | 0,75 |
| **Total** | **10** |

Tomar las fotos y entrenar van aparte.

## 🎩 Trucos y atajos

- **Toma las fotos el primer día**: todo lo demás depende de ellas.
- **Diez fotos en un lugar nuevo valen más que cincuenta en el mismo.**
- **Haz la práctica 03 mientras se entrena algo o en un rato corto**: no la necesitas para el proyecto.

## 📌 Entregables

- `audit.py`, `make_far.py`, `tiles.py`, `test_tiles.py`, `open_vocab.py` y `select_photos.py`
- `grow_dataset.py` completo, y `ablation.py`, `score_runs.py` y `tracker.py` con `--plan`
- `selection.json`, `experiments_data.toml`, `dataset_v2.json`, `decision_data.json`, `model_v3.json`, `metrics_v3.json`, `metrics_v3_hard.json` y `data_report.md`
- La [rúbrica](rubrica-evaluacion.md) respondida antes de mirar las respuestas

## ✅ Verificación

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 10
# 14/14 comprobaciones superadas.
```

## 🔗 Navegación

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Glosario — Semana 09](../week-09-aumento_de_datos_y_experimentos/5-glosario/README.md) | [Qué le falta al dataset](1-teoria/01-que-le-falta-al-dataset.md) |
