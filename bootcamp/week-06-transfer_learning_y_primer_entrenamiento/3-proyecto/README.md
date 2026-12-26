# Proyecto — Modelo v1

> El primer detector que reconoce **tus** objetos, con un registro que permite repetirlo y una lista honesta de lo que falla.

**Tiempo estimado**: 3 h 15 min, sin contar la espera del entrenamiento

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Un programa, `train.py`, que comprueba el dataset, entrena, se recupera de un corte con el mismo comando y deja en
`model_v1.json` todo lo necesario para repetir el modelo.

## 📦 Qué añade esta semana

| Archivo | Qué es | Quién lo usa después |
|---|---|---|
| `train.py` | Entrena y reanuda | Semanas 08 y 09: otros modelos y opciones |
| `colab/` | Entorno con GPU y cuaderno | Hasta la semana 11 |
| `models/v1.pt` | Tu detector, fuera de git | Semana 07: métricas y errores |
| `model_v1.json` | Cómo se hizo y qué nota sacó | Semana 09: comparación con el modelo v2 |
| `training_report.md` | Curvas, antes y después | Semana 07: análisis de errores |

## ✅ Requisitos verificables

- En tus ensayos, partir de yolo26n supera a empezar de cero
- El ensayo cortado se reanudó y tiene sus 12 épocas, sin repetir ninguna
- El entorno de Colab usa las mismas versiones que tu equipo
- train.py no tiene TODO pendientes
- load_dataset acepta tu dataset y rechaza uno alterado
- next_step distingue empezar, reanudar y terminado
- read_history y best_row leen las épocas y eligen la mejor
- El modelo v1 se entrenó con tu dataset v1 y partió de yolo26n
- models/v1.pt es el archivo que registra model_v1.json
- model_v1.json coincide con las curvas de runs/v1, con 30 épocas o más
- El modelo aprendió: su mejor época supera a la primera
- models/v1.pt detecta tus clases, en orden
- detect.py acepta --model
- Git ignora los pesos, los entrenamientos y el paquete para Colab
- training_report.md no tiene ningún PENDIENTE

## 🚦 Paso a paso

### Paso 1: Copiar los archivos iniciales

```bash
cd ~/code/vision
STARTER=~/code/bc-yolo/bootcamp/week-06-transfer_learning_y_primer_entrenamiento/3-proyecto/starter
cp "$STARTER/train.py" "$STARTER/training_report.md" .
ls colab
# pyproject.toml  train_colab.ipynb  uv.lock
```

Si falta `colab/`, cópiala como en la práctica 04. `train.py` reutiliza `fingerprint` de tu `dataset.py`.

### Paso 2: Completar el código

En orden, borrando cada `raise NotImplementedError`:

| TODO | Función | Te ayuda |
|:--:|---|---|
| 1 | `load_dataset` | `json.loads(Path(...).read_text(encoding="utf-8"))` lee el resumen |
| 2 | `next_step` | `last.is_file()` primero. Es la época `-1` que viste en la práctica 03 |
| 3 | `read_history` | `csv.DictReader`, como en `curves.py`. `columns.items()` da el nombre corto y el largo |
| 4 | `best_row` | `max(history, key=lambda row: ...)`. Con dos notas iguales, Ultralytics conserva la última |
| 5 | `train` | La llamada de `try_train.py`, con las opciones que llegan en `args` |

**¿Por qué `next_step` y no `resume=True` siempre?** Porque Ultralytics no avisa si el entrenamiento ya terminó: empieza
otro con un dataset de ejemplo. Tu programa distingue los tres casos y por eso puedes repetir el mismo comando sin pensar.

Prueba los TODO 1 a 4 sin entrenar:

```bash
cd ~/code/vision
uv run python -c "
from pathlib import Path
from train import best_row, load_dataset, next_step, read_history
print(load_dataset('v1')['photos'])
print(next_step(Path('runs/nada/last.pt')), next_step(Path('runs/try/cut/weights/last.pt')))
print(best_row(read_history(Path('runs/try/pretrained/results.csv'))))
"
# {'train': 50, 'val': 20, 'test': 10}
# start finished
# {'epoch': 26, 'train_box': 0.59976, 'train_cls': 0.88301, 'val_box': 0.5813, 'val_cls': 0.70608, 'map50': 1.0, 'map50_95': 0.91543}
```

El TODO 5 se prueba con un entrenamiento de verdad, corto:

```bash
cd ~/code/vision
uv run python train.py --name test --epochs 2 --imgsz 320 | tail -n 1
# mejor época: 1 de 2, mAP50 0.48, mAP50-95 0.26
rm -r runs/test
```

Hazlo **antes** de subir nada: un error aquí cuesta un minuto; en Colab, la sesión.

### Paso 3: Entrenar el modelo v1

Arma de nuevo el paquete, porque ahora incluye `train.py`, y reemplaza el de Drive:

```bash
cd ~/code/vision
rm -f output/vision-v1.zip
uv run python -m zipfile -c output/vision-v1.zip *.py domain.toml dataset_v1.json datasets colab
```

En Colab ejecuta las celdas 1, 2, 3 y 5 del cuaderno. La 5 entrena 100 épocas y guarda en Drive. Mientras corre, deja la
pestaña abierta.

**Si se corta**, abre el cuaderno otra vez y ejecuta las mismas celdas. En una prueba con un corte a propósito en la época 12:

```text
dataset v1 verificado, huella 26d89fef31ef
reanudo /content/drive/MyDrive/vision/runs/v1
...
Resuming training /content/drive/MyDrive/vision/runs/v1/weights/last.pt from epoch 13 to 100 total epochs
```

Córtalo tú una vez, con **Entorno de ejecución > Desconectar y eliminar entorno de ejecución**, antes de la época 20. Así
sabes que funciona antes de necesitarlo.

Al terminar, la última línea resume el resultado. En la prueba, con dibujos sencillos:

```text
mejor época: 38 de 68, mAP50 1.00, mAP50-95 0.96
```

Se detuvo en la época 68, y no en la 100, por la parada temprana: pasaron 30 épocas sin superar la 38.

**Tu nota será más baja**, y es normal: las fotos reales tienen sombras, objetos tapados y fondos variados. No hay una
nota mínima para aprobar. Lo que se evalúa es que sepas explicarla.

> **Sin Colab**: entrena en tu equipo con
> `cd ~/code/vision && uv run python train.py --name v1 --epochs 50 --imgsz 320`. Es válido para todas las
> comprobaciones. Escribe en el informe por qué lo hiciste así.

### Paso 4: Traer el modelo a tu equipo

La **celda 6** crea `model-v1.zip` en la carpeta `vision` de Drive. Descárgalo, cópialo a `~/code/vision/output` y
descomprímelo:

```bash
cd ~/code/vision
uv run python -m zipfile -e output/model-v1.zip runs
cp runs/v1/weights/best.pt models/v1.pt
cp runs/v1/model.json model_v1.json
sha256sum models/v1.pt | cut -c1-12
grep weights_sha256 model_v1.json
# 9f0277d65676
#   "weights_sha256": "9f0277d65676e3a48d81ddb33ec0e4dd95f4c159a95ca02d7a76ac05b5bc292d",
```

Si entrenaste en tu equipo, ejecuta solo los dos `cp` y la comprobación.

**Verifica**: los 12 caracteres coinciden con el comienzo de `weights_sha256`. Después desconecta Colab.

### Paso 5: Comparar antes y después

**Por qué**: el mAP resume; mirar tus fotos explica. En la semana 01 contaste aciertos a mano con `yolo26n.pt`. Repite el
conteo con tu modelo.

Primero, `detect.py` necesita aceptar otros pesos. Agrega esta línea debajo de la de `--conf`:

```python
    parser.add_argument("--model", default=MODEL_PATH, help="archivo de pesos")
```

Y cambia `MODEL_PATH` por `args.model` en los otros dos lugares donde se usa: `YOLO(MODEL_PATH)` y
`"model": MODEL_PATH`. Sin `--model`, el programa hace lo mismo que antes.

```bash
cd ~/code/vision
uv run python detect.py photos/domain --model models/v1.pt --conf 0.25
explorer.exe output   # Windows con WSL2
xdg-open output       # Linux con escritorio
```

Usa el mismo umbral que anotaste en `report.md`. Si alguna de esas fotos quedó en train, dilo en el informe: acertar en una
foto que el modelo ya vio no demuestra nada. **No uses las fotos de test**: siguen guardadas hasta el final.

### Paso 6: Escribir el informe

Completa `training_report.md`. Los números de las curvas están en `model_v1.json`, en `first`, `best` y `last`. Para el
diagnóstico, compara tus curvas con las de la práctica 02 y abre `runs/v1/results.svg`.

### Paso 7: Comprobar y guardar

```bash
cd ~/code/vision
git add train.py detect.py colab model_v1.json training_report.md
git commit -m "feat: train model v1"
git status --short
```

La última orden no imprime nada.

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 06
# ...
# 15/15 comprobaciones superadas.
```

## 🎨 Criterios de calidad

- El diagnóstico cita números de las curvas, no impresiones.
- El informe muestra al menos un fallo concreto, con el nombre de la foto.
- No cambiaste la semilla ni las opciones hasta que la nota saliera mejor.

## 💡 Adaptación a tu dominio

| Si en tu dominio... | Entonces |
|---|---|
| Los objetos son pequeños en la foto | No bajes de `--imgsz 640`. En la semana 10 pruebas mosaicos |
| Izquierda y derecha importan | Agrega `fliplr=0` a la llamada de `train` y anótalo en el informe |
| Una clase ya está en COCO | Compárala por separado: ahí la mejora será menor |
| No puedes subir las fotos | Entrena en tu equipo, como indica el paso 3 |

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `no coincide con la huella` | El dataset cambió después de registrarlo | Constrúyelo de nuevo con la misma semilla |
| `ya estaba terminado` y querías otro | Ese nombre ya existe | Usa otro `--name`, o borra `runs/v1` si no te sirve |
| `CUDA out of memory` | El lote no cabe | Borra `runs/v1` en Drive y repite con `--batch 8` |
| La huella de `v1.pt` no coincide | Mezclaste archivos de dos entrenamientos | Repite el paso 4 completo |
| La nota queda en 0 | Etiquetas corridas o clases cambiadas | Mira `train_batch0.jpg`, como en la práctica 01 |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 04 — Preparar Colab](../2-practicas/04-preparar-colab.md) | [Rúbrica de evaluación — Semana 06](../rubrica-evaluacion.md) |
