# Proyecto — Un modelo v2 con pruebas

> Al final tienes una tabla de experimentos y una decisión. Puede que la decisión sea no cambiar nada, y también vale.

**Tiempo estimado**: 3 h, más el entrenamiento sin supervisión

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Escribir `tracker.py`, un programa que registra tus experimentos en PostgreSQL, comprueba que correspondan al plan, los resume y aplica
una regla para decidir de dónde sale el modelo v2.

## 📦 Qué añade esta semana

| Archivo | Qué es | Quién lo usa después |
|---|---|---|
| `train.py` con `--set` y `ablation.py` | Ejecutan un plan de experimentos | Semana 10: comparar dataset v1 y v2 |
| `tracking/` | Base de datos de experimentos | Semana 14: la base del servicio. Semana 15: versiones de modelos |
| `score_runs.py` y `tracker.py` | Miden, registran y deciden | Semana 10 |
| `experiments.csv` y `decision.json` | Resultados y decisión, en git | Semana 16: model card |
| `models/v2.pt` | El modelo elegido | Semana 10 en adelante |

## ✅ Requisitos verificables

- augment.py pasa sus pruebas
- train.py acepta --set y rechaza opciones desconocidas
- El plan tiene al menos 3 experimentos y 2 semillas
- La base de datos solo escucha en 127.0.0.1 y git ignora sus claves
- Todas las tablas y columnas tienen descripción
- tracker.py no tiene TODO pendientes
- check_run encuentra otra semilla, otra opción, otra base y otros pesos
- La consulta SUMMARY coincide con experiments.csv
- decide exige las tres condiciones
- experiments.csv tiene todos los entrenamientos del plan
- decision.json sale de tu regla y del plan actual
- models/v2.pt es el entrenamiento que señala decision.json, y sus métricas son suyas
- Git guarda el plan, los resultados y el informe, no los pesos ni las claves
- experiment_report.md no tiene ningún PENDIENTE

## 🚦 Paso a paso

### Paso 1: Copiar los archivos iniciales

```bash
cd ~/code/vision
STARTER=~/code/bc-yolo/bootcamp/week-09-aumento_de_datos_y_experimentos/3-proyecto/starter
cp "$STARTER/score_runs.py" "$STARTER/tracker.py" "$STARTER/experiment_report.md" .
```

Completa ya la primera parte de `experiment_report.md`, "Antes de entrenar". Ahí fijas la ganancia mínima. Escríbela sin haber visto
ninguna nota.

### Paso 2: Completar el código

En orden, borrando cada comentario `TODO` y cada `raise NotImplementedError`:

| TODO | Dónde | Te ayuda |
|:--:|---|---|
| 1 | `check_run` | Arma un diccionario con lo encontrado y otro con lo esperado, y compara clave por clave |
| 2 | `SUMMARY` | La consulta 4 de la práctica 04. `WHERE` va antes de `GROUP BY`, y `%s`, sin comillas |
| 3 | `decide` | Las tres condiciones de la [teoría 05](../1-teoria/05-decidir-sin-enganarte.md). `max(..., default=None)` resuelve el final |

En el TODO 2 puedes agrupar por `experiment.id` y mostrar `experiment.name`: el `id` es la clave primaria y PostgreSQL sabe que a cada
uno le corresponde un solo nombre.

Prueba el 1 y el 3 sin modelos:

```bash
cd ~/code/vision
uv run python -c "
from tracker import check_run, decide
record = {'base': {'file': 'yolo26n.pt'}, 'dataset': {'version': 'v1'}, 'settings': {'epochs': 50, 'seed': 0},
          'tuning': {'hsv_v': 0.8}, 'weights_sha256': 'abc'}
scores = {'weights_sha256': 'abc'}
common = {'base': 'models/yolo26n.pt', 'data': 'v1', 'epochs': 50}
print(check_run(record, scores, 'abc', common, {'hsv_v': 0.8}, 0), check_run(record, scores, 'abc', common, {'hsv_v': 0.6}, 1))
target = {'base': {'low': 0.50, 'mean': 0.55, 'high': 0.60}, 'light': {'low': 0.62, 'mean': 0.66, 'high': 0.70}}
guard = {'base': {'mean': 0.80}, 'light': {'mean': 0.79}}
print(decide(target, guard, 'base', 0.05), decide(target, guard, 'base', 0.20))
"
# [] ['hsv_v', 'seed']
# light None
```

El orden dentro de la segunda lista puede ser otro.

### Paso 3: Traer y medir los entrenamientos

Si entrenaste en Colab, descarga `ablation.zip` de la carpeta `vision` de Drive y cópialo a `~/code/vision/output`. Desconecta el
entorno.

```bash
cd ~/code/vision
uv run python -m zipfile -e output/ablation.zip runs   # solo si viene de Colab
uv run python score_runs.py
# base_s0        v1 0.989  hard 0.976
# base_s1        v1 0.982  hard 0.936
# base_s2        v1 0.992  hard 0.970
# light_s0       v1 0.993  hard 0.986
# ...
```

Son los resultados reales de la prueba, con dibujos. `base_s0` repite a v1, porque tiene su misma semilla y sus mismas opciones.

### Paso 4: Registrar y decidir

Cambia 0.02 por la ganancia mínima que escribiste en el informe:

```bash
cd ~/code/vision
uv run --env-file tracking/.env python tracker.py --target hard --guard v1 --min-gain 0.02
# 9 entrenamientos registrados
# hard  base         media 0.961  de 0.936 a 0.976  (3 semillas)
# hard  light        media 0.981  de 0.976 a 0.986  (3 semillas)
# hard  no_mosaic    media 0.924  de 0.875 a 0.951  (3 semillas)
# v1    base         media 0.988  de 0.982 a 0.992  (3 semillas)
# v1    light        media 0.991  de 0.989 a 0.993  (3 semillas)
# v1    no_mosaic    media 0.992  de 0.991 a 0.993  (3 semillas)
# ganador: ninguno. v2 sale de runs/base_s0
```

En la prueba no ganó nadie. Con tres decimales, la peor `light` y la mejor `base` parecen iguales. En `experiments.csv` están completas:
0,9755 contra 0,9763.

**No cambies la regla para que gane tu favorita.** Tampoco agregues semillas de una en una hasta que gane. Si quieres otra prueba, escribe un
plan nuevo, con más semillas para todos, y ejecútalo completo.

Pregúntale algo más a tu base, por ejemplo qué entrenamiento sacó la peor nota:

```bash
cd ~/code/vision/tracking
docker compose exec -T db psql -U vision -d vision -c "
SELECT experiment.name, run.seed, evaluation.folder, evaluation.map50_95
FROM evaluation
JOIN run ON run.id = evaluation.run_id
JOIN experiment ON experiment.id = run.experiment_id
ORDER BY evaluation.map50_95 LIMIT 3"
```

### Paso 5: Publicar v2

Copia el entrenamiento que señala `decision.json`, sea cual sea:

```bash
cd ~/code/vision
RUN=$(uv run python -c "import json; print(json.load(open('decision.json'))['v2'])")
echo "$RUN"
cp "runs/$RUN/weights/best.pt" models/v2.pt
cp "runs/$RUN/model.json" model_v2.json
```

Evalúalo con **los mismos costos** de la semana 07. Cambia el 1 y el 3 por los tuyos:

```bash
cd ~/code/vision
uv run python evaluate.py --model models/v2.pt --data v1 --name v2 --cost-false 1 --cost-missed 3
uv run python evaluate.py --model models/v2.pt --data hard --name v2_hard --cost-false 1 --cost-missed 3
```

Si no hubo ganador, v2 tiene la receta de v1 y sus notas serán casi las mismas. Dilo así en el informe: "v2 no mejora a v1".

### Paso 6: Escribir el informe

Completa el resto de `experiment_report.md`. Los números están en `decision.json`, `metrics_v1.json`, `metrics_hard.json`, `metrics_v2.json` y
`metrics_v2_hard.json`.

### Paso 7: Comprobar y guardar

```bash
cd ~/code/vision
git add score_runs.py tracker.py experiments.csv decision.json model_v2.json metrics_v2.json metrics_v2_hard.json experiment_report.md
git commit -m "feat: track experiments and choose model v2"
git status --short
```

La última orden no imprime nada.

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 09
# ...
# 14/14 comprobaciones superadas.
```

Cuando termines, puedes apagar la base. Los datos quedan en su volumen:

```bash
cd ~/code/vision/tracking
docker compose stop
```

## 🎨 Criterios de calidad

- Cada hipótesis sale de un error que viste, no de una lista de opciones.
- El commit del plan es anterior al de los resultados.
- El informe cuenta también lo que salió mal.
- Las conclusiones no dicen más de lo que permiten tus semillas.

## 💡 Adaptación a tu dominio

| Si en tu dominio... | Entonces |
|---|---|
| Hay texto, flechas o lados distintos | Prueba `fliplr = 0.0` |
| Los objetos aparecen en cualquier ángulo | Prueba `degrees = 15.0` y mira antes cómo quedan las cajas |
| El color distingue tus clases | Prueba `hsv_h = 0.0` |
| Nunca trabaja con poca luz | Tu `--target` es `v1`. Usa `--guard hard` |

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `no corresponde al plan: hsv_v` | Cambiaste el plan después de entrenar, o la carpeta es de otra prueba | Vuelve al plan con el que entrenaste, o entrena con un nombre nuevo |
| `No existe runs/.../scores.json` | Falta medir | Paso 3 |
| `connection failed` | La base está detenida, o faltó `--env-file` | `docker compose up -d --wait` en `tracking` |
| `the query has 0 placeholders but 1 parameters were passed` | Quitaste `%s` de `SUMMARY` | Déjalo en el `WHERE` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 04 — Preguntar con SQL](../2-practicas/04-preguntar-con-sql.md) | [Rúbrica de evaluación — Semana 09](../rubrica-evaluacion.md) |
