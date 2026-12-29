# Semana 09 — Aumento de datos, hiperparámetros y experimentos

> Dejas de probar opciones a ver qué pasa. Esta semana planeas experimentos, los registras en una base de datos y decides con una regla.

## 🎯 Objetivos de la Semana

Al terminar eres capaz de:

- Elegir los aumentos que tienen sentido en tu dominio y explicar qué le pasa a la caja
- Diseñar una ablación con hipótesis, referencia y varias semillas
- Guardar experimentos en PostgreSQL y consultarlos con SQL
- Decidir si un cambio mejora tu modelo, y aceptar cuando no está demostrado

## 📋 Prerrequisitos

- La [Semana 08](../week-08-arquitectura_de_yolo/README.md) terminada: `check_week.py 08` en 13/13
- `datasets/v1`, `datasets/hard` y los costos que elegiste en la semana 07
- Docker, instalado desde la semana 05, y el cuaderno de Colab de la semana 06, si entrenas allí

## 📝 Contenidos

### Teoría

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Aumento de datos](1-teoria/01-aumento-de-datos.md) | 25 min |
| 02 | [Hiperparámetros](1-teoria/02-hiperparametros.md) | 20 min |
| 03 | [Experimentos que responden algo](1-teoria/03-experimentos-que-responden-algo.md) | 25 min |
| 04 | [Tablas y SQL](1-teoria/04-tablas-y-sql.md) | 30 min |
| 05 | [Decidir sin engañarte](1-teoria/05-decidir-sin-enganarte.md) | 25 min |

### Prácticas

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Ver los aumentos](2-practicas/01-ver-los-aumentos.md) | 45 min |
| 02 | [Lanzar los experimentos](2-practicas/02-lanzar-los-experimentos.md) | 1 h |
| 03 | [PostgreSQL en Docker](2-practicas/03-postgresql-en-docker.md) | 45 min |
| 04 | [Preguntar con SQL](2-practicas/04-preguntar-con-sql.md) | 45 min |

### Proyecto

[Un modelo v2 con pruebas](3-proyecto/README.md): tus experimentos registrados y una decisión que puedes defender.

## ⏱️ Distribución del Tiempo (10 horas)

| Actividad | Horas |
|---|:--:|
| Teoría | 2 |
| Prácticas | 3,25 |
| Proyecto | 3 |
| Repaso de errores | 1 |
| Autoevaluación con la rúbrica | 0,75 |
| **Total** | **10** |

El entrenamiento va aparte: corre solo mientras haces las prácticas 03 y 04.

## 🎩 Trucos y atajos

- **Lanza los experimentos al principio de la semana**: son varios entrenamientos y Colab puede cortarte.
- **Escribe la ganancia mínima antes de ver notas**: después siempre parece razonable la que le conviene a tu favorita.
- **Lee las consultas SQL desde `FROM`**, no desde `SELECT`.

## 📌 Entregables

- `augment.py`, `test_augment.py`, `see_augment.py`, `ablation.py` y `train.py` con `--set`
- `tracking/` sin su `.env`, `test_schema.py`, `score_runs.py` y `tracker.py` completo
- `experiments.toml`, `experiments.csv`, `decision.json`, `model_v2.json`, `metrics_v2.json`, `metrics_v2_hard.json` y `experiment_report.md`
- La [rúbrica](rubrica-evaluacion.md) respondida antes de mirar las respuestas

## ✅ Verificación

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 09
# 14/14 comprobaciones superadas.
```

## 🔗 Navegación

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Glosario — Semana 08](../week-08-arquitectura_de_yolo/5-glosario/README.md) | [Aumento de datos](1-teoria/01-aumento-de-datos.md) |
