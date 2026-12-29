# Proyecto — Un dataset v2 con mejora medida

> Quince fotos bien elegidas pueden hacer más que todos los cambios de opciones de la semana pasada. O no. Lo vas a medir.

**Tiempo estimado**: 3 h, más el entrenamiento sin supervisión

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Etiquetar las fotos elegidas, construir `datasets/v2` sin tocar val ni test, y decidir con la regla de la semana 09 si el dataset nuevo produce un modelo
mejor.

## 📦 Qué añade esta semana

| Archivo | Qué es | Quién lo usa después |
|---|---|---|
| `audit.py` | Cuenta y mide las cajas | Semana 16: model card |
| `tiles.py` | Detección por recortes | Tu sistema, si tus objetos son pequeños |
| `select_photos.py` y `grow_dataset.py` | Eligen fotos y crean versiones del dataset | Semana 15: volver a entrenar con datos nuevos |
| `datasets/v2` y `dataset_v2.json` | El dataset nuevo y su huella | Semana 11 en adelante |
| `models/v3.pt` | El modelo que sale de la decisión | Semana 11 en adelante |

## ✅ Requisitos verificables

- audit.py calcula el tamaño que ve la red
- tiles.py pasa sus pruebas
- clip está fijado a un commit y open_vocab.py entiende las frases
- select_photos.py mide la duda y respeta el tope por sesión
- selection.json tiene 10 fotos o más, de 2 sesiones nuevas o más
- grow_dataset.py no tiene TODO pendientes
- find_leaks encuentra fotos de sesiones de val y test
- changed_files y class_shares responden bien
- datasets/v2 es v1 más las fotos elegidas, con val y test iguales
- ablation.py compara datasets y el plan anterior sigue funcionando
- decision_data.json sale de tu regla y del plan de datos
- models/v3.pt es el entrenamiento que señala decision_data.json, y sus métricas son suyas
- Git guarda el código, los planes y los resultados, no las fotos ni los pesos
- data_report.md no tiene ningún PENDIENTE

## 🚦 Paso a paso

### Paso 1: Etiquetar las fotos elegidas

Arranca Label Studio:

```bash
cd ~/code/vision/labeling
docker compose up -d --wait
```

Crea el proyecto `vision-v2` con **solo** las fotos de `photos/to_label` y la misma configuración de la semana 05. Antes de empezar, vuelve a leer tu
`labeling_guide.md`: si hoy dibujas las cajas con otro criterio, v2 enseña dos cosas distintas.

- Las fotos sin objetos también llevan **Submit**.
- Al terminar, exporta en formato **YOLO** y guarda el archivo como `photos/export/v2.zip`.

```bash
cd ~/code/vision
uv run python -m zipfile -e photos/export/v2.zip photos/export/v2
uv run python draw_labels.py photos/export/v2 | tail -n 1
# 15 fotos, {'cinta métrica': 14, 'cuaderno': 6, 'taza': 11}
```

Mira todas las fotos de `output/labels`. Después detén Label Studio:

```bash
cd ~/code/vision/labeling
docker compose stop
```

### Paso 2: Completar grow_dataset.py

```bash
cd ~/code/vision
cp ~/code/bc-yolo/bootcamp/week-10-mejorar_los_datos/3-proyecto/starter/grow_dataset.py .
```

En orden, borrando cada comentario `TODO` y cada `raise NotImplementedError`:

| TODO | Dónde | Te ayuda |
|:--:|---|---|
| 1 | `find_leaks` | `sessions.get(nombre)` devuelve `None` si la sesión es nueva |
| 2 | `changed_files` | Con `before \| after` recorres los nombres de los dos |
| 3 | `class_shares` | `sum(boxes.values())` y `round(x, 2)` |

Pruébalos sin fotos:

```bash
cd ~/code/vision
uv run python -c "
from grow_dataset import changed_files, class_shares, find_leaks
sessions = {'sala_dia': 'train', 'sala_noche': 'val', 'patio_dia': 'test'}
print(find_leaks(['sala_dia__1.jpg', 'sala_noche__1.jpg', 'patio_dia__2.jpg', 'nueva__1.jpg'], sessions))
print(changed_files({'a': '1', 'b': '2', 'c': '3'}, {'a': '1', 'b': '9', 'd': '4'}))
print(class_shares({'taza': 1, 'cuaderno': 3}), class_shares({'taza': 0}))
"
# ['sala_noche__1.jpg', 'patio_dia__2.jpg']
# ['b', 'c', 'd']
# {'taza': 0.25, 'cuaderno': 0.75} {'taza': 0.0}
```

### Paso 3: Construir v2

```bash
cd ~/code/vision
uv run python grow_dataset.py photos/export/v2 --base v1 --version v2
# train: de 50 a 65 fotos
#   cinta métrica    de  27 cajas (29%) a  41 (33%)
#   cuaderno         de  32 cajas (35%) a  38 (31%)
#   taza             de  33 cajas (36%) a  44 (36%)
# val y test: iguales a v1
# huella: 1bb879a9e412
```

Tus números y tu huella son distintos. Compruébalo con la radiografía:

```bash
cd ~/code/vision
uv run python audit.py v2 --imgsz 320
```

### Paso 4: Enseñarles a comparar datasets

Las herramientas de la semana 09 leen un solo plan y un solo dataset. Son cambios pequeños en tres archivos.

**`ablation.py`**. En `commands`, reemplaza la línea de `changes = [...]`:

```python
            changes = [
                text
                for key, value in item["changes"].items()
                for text in (("--data", value) if key == "data" else ("--set", f"{key}={value}"))
            ]
```

En `main`, encima del argumento `--project`:

```python
    parser.add_argument("--plan", type=Path, default=Path("experiments.toml"), help="plan que se ejecuta")
```

Y en el `for` de `main`, cambia `read_plan()` por `read_plan(args.plan)`.

**`score_runs.py`**. Agrega `import argparse` arriba de `import json`, y en `main` reemplaza `plan = read_plan()`:

```python
    parser = argparse.ArgumentParser(description="Mide los entrenamientos de un plan")
    parser.add_argument("--plan", type=Path, default=Path("experiments.toml"))
    plan = read_plan(parser.parse_args().plan)
```

**`tracker.py`**. En `load`, reemplaza la línea de `problems = check_run(...)`:

```python
                # "data" no es una opción de --set: reemplaza al dataset común.
                options = dict(experiment["changes"])
                common = plan["common"] | {"data": options.pop("data", plan["common"]["data"])}
                problems = check_run(record, scores, sha256, common, options, seed)
```

En `main`, encima del argumento `--target`:

```python
    parser.add_argument("--plan", type=Path, default=Path("experiments.toml"))
    parser.add_argument("--model", default="v2", help="nombre del modelo que sale de la decisión")
```

Cambia `read_plan()` por `read_plan(args.plan)`, y encima de `winner = decide(...)` agrega:

```python
    # La base guarda también los experimentos de otros planes.
    names = [item["name"] for item in plan["experiments"]]
    target, guard = ({name: rows[name] for name in names} for rows in (target, guard))
```

En el diccionario `decision`, cambia la clave `"v2"` por `args.model`, sin comillas. Reemplaza la línea de `Path("decision.json").write_text(...)`:

```python
    # experiments_data.toml deja decision_data.json.
    output = args.plan.with_suffix(".json").name.replace("experiments", "decision")
    Path(output).write_text(json.dumps(decision, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
```

Y el último `print`:

```python
    print(f"ganador: {winner or 'ninguno'}. {args.model} sale de runs/{decision[args.model]}")
```

**Verifica** que el plan anterior siga funcionando y que el nuevo use los dos datasets:

```bash
cd ~/code/vision
uv run python ablation.py --dry-run | wc -l
# 9
uv run python ablation.py --plan experiments_data.toml --dry-run
# train.py --name base_s0 --seed 0 --project runs --base models/yolo26n.pt --data v1 --epochs 50 ...
# train.py --name data_v2_s0 --seed 0 --project runs --base models/yolo26n.pt --data v1 --epochs 50 ... --data v2
# ...
```

`--data` aparece dos veces en las líneas de `data_v2`. Vale la última.

### Paso 5: Entrenar

Arma el paquete con el dataset y el plan nuevos, y reemplaza el de Drive:

```bash
cd ~/code/vision
rm -f output/vision-v1.zip
uv run python -m zipfile -c output/vision-v1.zip *.py domain.toml experiments_data.toml dataset_v1.json dataset_v2.json datasets colab
```

En Colab ejecuta las celdas 1, 2 y 3 de tu cuaderno y agrega una de código:

```bash
%%bash
set -e
cd /content/vision
/content/bin/uv run --project colab python ablation.py --plan experiments_data.toml --project /content/drive/MyDrive/vision/runs
cd /content/drive/MyDrive/vision/runs
python3 -m zipfile -c ../ablation_data.zip data_v2_s[0-9]
```

Los de `base` ya están en Drive desde la semana 09 y se saltan. Si tu base es small, agrega antes de `ablation.py` las dos líneas de la semana 08 que
descargan y verifican `yolo26s.pt`. Al terminar, descarga `ablation_data.zip`, cópialo a `~/code/vision/output` y desconecta el entorno.

> **¿Entrenas en tu equipo?** `cd ~/code/vision && uv run python ablation.py --plan experiments_data.toml`. Son tres entrenamientos nuevos,
> un poco más largos que los de la semana 09 porque hay más fotos.

### Paso 6: Medir y decidir

Enciende la base de datos y cambia 0.02 por la ganancia mínima de tu informe:

```bash
cd ~/code/vision/tracking
docker compose up -d --wait
cd ~/code/vision
uv run python -m zipfile -e output/ablation_data.zip runs   # solo si viene de Colab
uv run python score_runs.py --plan experiments_data.toml
uv run --env-file tracking/.env python tracker.py --plan experiments_data.toml --model v3 --target hard --guard v1 --min-gain 0.02
# 6 entrenamientos registrados
# hard  base         media 0.961  de 0.936 a 0.976  (3 semillas)
# hard  data_v2      media 0.992  de 0.988 a 1.000  (3 semillas)
# v1    base         media 0.988  de 0.982 a 0.992  (3 semillas)
# v1    data_v2      media 0.995  de 0.992 a 1.000  (3 semillas)
# ganador: data_v2. v3 sale de runs/data_v2_s0
```

Son los resultados de la prueba, con dibujos. Con tus fotos puede no ganar nadie. En ese caso v3 sale de `base`, y el informe lo dice.

La decisión queda en `decision_data.json`. La de la semana 09 no cambia.

### Paso 7: Publicar v3

Cambia el 1 y el 3 por **los mismos costos** de la semana 07:

```bash
cd ~/code/vision
RUN=$(uv run python -c "import json; print(json.load(open('decision_data.json'))['v3'])")
echo "$RUN"
cp "runs/$RUN/weights/best.pt" models/v3.pt
cp "runs/$RUN/model.json" model_v3.json
uv run python evaluate.py --model models/v3.pt --data v1 --name v3 --cost-false 1 --cost-missed 3
uv run python evaluate.py --model models/v3.pt --data hard --name v3_hard --cost-false 1 --cost-missed 3
```

En la prueba, v2 omitía una cinta en `hard` y v3 las encuentra todas. Una cinta es poco: la prueba de la mejora son las tres semillas, no esa foto.

### Paso 8: Escribir el informe

Completa el resto de `data_report.md`. Los números están en `dataset_v2.json`, `decision_data.json` y los `metrics_*.json`.

### Paso 9: Comprobar y guardar

```bash
cd ~/code/vision
git add grow_dataset.py ablation.py score_runs.py tracker.py dataset_v2.json experiments.csv decision_data.json model_v3.json metrics_v3.json metrics_v3_hard.json data_report.md
git commit -m "feat: build dataset v2 and choose model v3"
git status --short
```

La última orden no imprime nada.

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 10
# ...
# 14/14 comprobaciones superadas.
```

Conserva `photos/export/v2.zip` junto a `v1.zip`. Cuando termines, apaga la base:

```bash
cd ~/code/vision/tracking
docker compose stop
```

## 🎨 Criterios de calidad

- Las sesiones nuevas responden a un error que viste, no a lo que tenías a mano.
- El commit del plan es anterior al del dataset v2.
- Las etiquetas nuevas siguen la misma guía que las de v1.
- El informe no atribuye la mejora a una causa que no aislaste.

## 💡 Adaptación a tu dominio

| Si en tu dominio... | Entonces |
|---|---|
| Los objetos se ven siempre pequeños | Mide con `tiles.py` antes de tomar fotos: quizá no hace falta entrenar |
| Hay muchos falsos en fondos vacíos | Una de tus sesiones nuevas es solo de fondos, sin objetos |
| Una clase es escasa | Las tres sesiones la incluyen, con ejemplares distintos |
| Falla en una condición que `hard` no representa | Dilo en el informe: tu mejora puede existir y `hard` no mostrarla |

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `falta etiquetarla` | Usaste **Skip**, o repetiste la selección después de etiquetar | Completa las que faltan y exporta de nuevo |
| `tiene etiquetas, pero no está en photos/clean` | El proyecto de Label Studio tiene fotos que no elegiste | Bórralas del proyecto y exporta de nuevo |
| `su sesión ya está en val o test` | Cambiaste `selection.json` a mano | Vuelve a ejecutar `select_photos.py` |
| `datasets/v1 no coincide con la huella` | Modificaste v1 | Reconstruye v1 con la exportación y la semilla originales |
| `data_v2_s0 no corresponde al plan: data` | Falta el cambio de `load` en `tracker.py` | Paso 4 |
| `base_s0 no corresponde al plan` | `[common]` es distinto del de la semana 09 | Cópialo sin cambios |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 04 — Elegir qué etiquetar](../2-practicas/04-elegir-que-etiquetar.md) | [Rúbrica de evaluación — Semana 10](../rubrica-evaluacion.md) |
