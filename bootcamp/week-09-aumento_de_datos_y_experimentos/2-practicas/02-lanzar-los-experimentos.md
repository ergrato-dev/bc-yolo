# Práctica 02 — Lanzar los experimentos

> Escribe el plan, pruébalo en seco y deja el equipo trabajando mientras aprendes SQL.

**Tiempo estimado**: 1 h, más el entrenamiento sin supervisión

## 🎯 Qué vas a conseguir

- `train.py --set`, que cambia una opción y la deja anotada
- `experiments.toml`, tu plan, y `ablation.py`, que lo ejecuta entero

## 📋 Antes de empezar

- Termina la [práctica 01](01-ver-los-aumentos.md)
- Lee [Experimentos que responden algo](../1-teoria/03-experimentos-que-responden-algo.md)
- Ten a mano tu `error_report.md` de la semana 07 y tu `model_v1.json`

## Paso 1: Enseñarle opciones a train.py

**Por qué**: hoy solo puedes cambiar épocas, entrada, lote y semilla. Son seis cambios pequeños.

Debajo de la línea de `BASE`, la lista de lo que se puede tocar:

```python
# Opciones que un experimento puede cambiar, todas numéricas.
TUNABLE = ("lr0", "hsv_h", "hsv_s", "hsv_v", "degrees", "translate", "scale", "flipud", "fliplr", "mosaic", "close_mosaic")
```

En `train`, antes de `YOLO(args.base).train(`:

```python
    options = dict(args.set)
    if "lr0" in options:
        # Con optimizer=auto, Ultralytics ignora lr0. Esto repite lo que auto elige en entrenamientos cortos.
        options |= {"optimizer": "AdamW", "momentum": 0.9, "warmup_bias_lr": 0.0}
```

En esa misma llamada, después de `workers=2,`:

```python
        **options,
```

En `write_record`, debajo de la línea de `"settings"`:

```python
        "tuning": {key: used[key] for key in TUNABLE},
```

Encima de `def main`:

```python
def option(text: str) -> tuple[str, float]:
    """Convierte "hsv_v=0.8" en ("hsv_v", 0.8)."""
    key, _, value = text.partition("=")
    if key not in TUNABLE:
        raise argparse.ArgumentTypeError(f"{key} no está entre {', '.join(TUNABLE)}")
    return key, int(value) if key == "close_mosaic" else float(value)
```

Y debajo del argumento `--project`:

```python
    parser.add_argument("--set", type=option, action="append", default=[], metavar="OPCIÓN=VALOR", help="cambia una opción")
```

`used` contiene las opciones con las que se entrenó de verdad, leídas de los pesos. Por eso `tuning` anota lo que pasó, no lo que pediste.

**Verifica** con una época, y mira qué recibe la red:

```bash
cd ~/code/vision
uv run python train.py --name preview --epochs 1 --imgsz 320 --set hsv_v=0.8 | tail -n 1
grep hsv_v runs/preview/model.json
#     "hsv_v": 0.8,
explorer.exe runs\\preview   # Windows con WSL2
xdg-open runs/preview        # Linux
```

Abre `train_batch0.jpg`. Hay fotos casi negras y otras muy claras. Compárala con `runs/v1/train_batch0.jpg`. Aquí no salen
mosaicos porque Ultralytics los apaga en las 10 últimas épocas, y esta prueba tiene una sola. Después borra la prueba:

```bash
cd ~/code/vision
rm -r runs/preview
uv run python train.py --name preview --set hue=3
# train.py: error: argument --set: hue no está entre lr0, hsv_h, hsv_s, hsv_v, ...
```

## Paso 2: Escribir el plan

**Por qué ahora**: después de ver las notas, cualquier plan parece el que tenías.

Crea `experiments.toml`. Este es el de la prueba:

```toml
# Qué se prueba, con qué opciones comunes y cuántas veces. Se escribe antes de entrenar.
seeds = [0, 1, 2]

[common]
base = "models/yolo26n.pt"
data = "v1"
epochs = 50
imgsz = 320
batch = 16
patience = 30

# El primero es la referencia: no cambia nada.
[[experiments]]
name = "base"
hypothesis = "Referencia con las opciones de v1"
changes = {}

[[experiments]]
name = "light"
hypothesis = "Ver fotos más oscuras al entrenar sube la nota en hard"
changes = { hsv_v = 0.8 }

[[experiments]]
name = "no_mosaic"
hypothesis = "Sin mosaico baja la nota: hay pocas fotos y poca variedad"
changes = { mosaic = 0.0 }
```

Adáptalo:

1. **`[common]`**: copia `epochs`, `imgsz`, `batch` y `patience` de `settings` en tu `model_v1.json`. Si en la semana 08 elegiste small, `base`
   es `models/yolo26s.pt`.
2. **`light` y `no_mosaic`**: cambia al menos uno por un experimento que salga de un error tuyo y de tu tabla de la práctica 01. Si los
   objetos aparecen inclinados, `degrees = 15.0`. Si tu dominio no admite el espejo, `fliplr = 0.0`.
3. **`hypothesis`**: qué esperas y en qué carpeta de fotos, en una frase.

Tres experimentos bastan. Cada uno más son tres entrenamientos más.

## Paso 3: El programa que lo ejecuta

Crea `ablation.py`:

```python
"""Entrena cada experimento de experiments.toml con cada semilla.

Uso:
    uv run python ablation.py --dry-run
    uv run python ablation.py

Si se corta, el mismo comando salta lo terminado y continúa donde iba.
"""

import argparse
import re
import subprocess
import sys
import tomllib
from pathlib import Path


def read_plan(path="experiments.toml"):
    """Lee el plan y comprueba que cada experimento cambie como máximo una opción."""
    plan = tomllib.loads(Path(path).read_text(encoding="utf-8"))
    names = [item["name"] for item in plan["experiments"]]
    if len(set(names)) != len(names) or len(set(plan["seeds"])) != len(plan["seeds"]):
        raise SystemExit("Hay nombres o semillas repetidos")
    for number, item in enumerate(plan["experiments"]):
        if not re.fullmatch(r"[a-z0-9_]+", item["name"]):
            raise SystemExit(f"{item['name']}: usa minúsculas, números y _")
        if len(item["changes"]) != (0 if number == 0 else 1):
            raise SystemExit(f"{item['name']}: el primero no cambia nada y los demás cambian una sola opción")
    return plan


def run_name(experiment, seed):
    return f"{experiment}_s{seed}"


def commands(plan, project):
    """Una orden de train.py por entrenamiento. Primero todos con una semilla, después con la otra."""
    common = [text for key, value in plan["common"].items() for text in (f"--{key}", str(value))]
    for seed in plan["seeds"]:
        for item in plan["experiments"]:
            changes = [text for key, value in item["changes"].items() for text in ("--set", f"{key}={value}")]
            name = run_name(item["name"], seed)
            yield ["train.py", "--name", name, "--seed", str(seed), "--project", str(project), *common, *changes]


def main():
    parser = argparse.ArgumentParser(description="Entrena todos los experimentos")
    parser.add_argument("--project", type=Path, default=Path("runs"), help="carpeta de resultados")
    parser.add_argument("--dry-run", action="store_true", help="muestra las órdenes y no entrena")
    args = parser.parse_args()
    for command in commands(read_plan(), args.project):
        print(" ".join(command), flush=True)
        if not args.dry_run:
            subprocess.run([sys.executable, *command], check=True)


if __name__ == "__main__":
    main()
```

- `tomllib` viene con Python y lee archivos TOML.
- `yield` entrega una orden cada vez, sin armar la lista completa.
- `subprocess.run` ejecuta `train.py` como si lo escribieras en la terminal. `check=True` se detiene si uno falla.
- `read_plan` rechaza un experimento que cambie dos opciones: es la regla de la teoría 03, puesta en código.

## Paso 4: Ensayar sin entrenar

```bash
cd ~/code/vision
uv run python ablation.py --dry-run
# train.py --name base_s0 --seed 0 --project runs --base models/yolo26n.pt --data v1 --epochs 50 ...
# train.py --name light_s0 --seed 0 --project runs --base models/yolo26n.pt --data v1 --epochs 50 ... --set hsv_v=0.8
# ...
```

**Verifica** que haya una línea por entrenamiento, 9 con el plan de la prueba, y que cada variante lleve un solo `--set`.

Multiplica lo que tardó v1 por ese número. Si no cabe en tus sesiones de Colab, quita una semilla antes de empezar, **no a la mitad**, y
dilo en el informe.

## Paso 5: Guardar el plan

```bash
cd ~/code/vision
git add train.py ablation.py experiments.toml
git commit -m "feat: plan the ablation before training"
git status --short
```

La última orden no imprime nada. El commit deja fechado el plan **antes** que los resultados.

## Paso 6: Entrenar

Arma el paquete, ahora con el plan, y reemplaza el de Drive:

```bash
cd ~/code/vision
rm -f output/vision-v1.zip
uv run python -m zipfile -c output/vision-v1.zip *.py domain.toml experiments.toml dataset_v1.json datasets colab
```

En Colab abre tu cuaderno de la semana 06, ejecuta las celdas 1, 2 y 3 y agrega una celda de código:

```bash
%%bash
set -e
cd /content/vision
/content/bin/uv run --project colab python ablation.py --project /content/drive/MyDrive/vision/runs
cd /content/drive/MyDrive/vision/runs
python3 -m zipfile -c ../ablation.zip *_s[0-9]
```

Si tu base es small, agrega antes de `ablation.py` las dos líneas de la semana 08 que descargan y verifican `yolo26s.pt`.

Si se corta, repite las celdas 1, 2, 3 y esta. Los entrenamientos terminados se saltan y el que estaba a medias continúa.

> **¿Entrenas en tu equipo?** `cd ~/code/vision && uv run python ablation.py`. En la prueba, los 9 tardaron 23 minutos en CPU, con 50
> dibujos, 50 épocas y entrada de 320. No midas velocidades mientras tanto.

Sigue con la práctica 03: no necesita que esto termine.

## ✅ Resultado

- [ ] `model.json` anota `hsv_v` con el valor que pedí
- [ ] Mi plan tiene una hipótesis que sale de un error mío
- [ ] El plan está en git antes de que termine el primer entrenamiento

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `NameError: name 'options' is not defined` | Falta el bloque de `options` en `train` | Paso 1, segundo fragmento |
| `los demás cambian una sola opción` | `changes` tiene dos opciones o ninguna | Sepáralas en dos experimentos |
| `ya estaba terminado`, pero cambiaste el plan | Existe una carpeta con ese nombre | Usa un nombre nuevo para el experimento nuevo |
| `TOMLDecodeError` | Falta una comilla o un corchete | El mensaje dice la línea |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 01 — Ver los aumentos](01-ver-los-aumentos.md) | [Práctica 03 — PostgreSQL en Docker](03-postgresql-en-docker.md) |
