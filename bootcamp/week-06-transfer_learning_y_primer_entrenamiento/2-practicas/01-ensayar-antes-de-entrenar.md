# Práctica 01 — Ensayar antes de entrenar

> Una época en tu equipo descubre los errores que en Colab te costarían la sesión.

**Tiempo estimado**: 40 min

## 🎯 Qué vas a conseguir

- `try_train.py`, para entrenamientos pequeños
- La prueba de que Ultralytics lee bien tu dataset
- Las fotos tal como las ve la red

## 📋 Antes de empezar

Lee [Partir de lo aprendido](../1-teoria/01-partir-de-lo-aprendido.md) y
[El entrenamiento de un detector](../1-teoria/02-el-entrenamiento-de-un-detector.md). Necesitas `datasets/v1` de la semana 05
y `models/yolo26n.pt` de la 01.

## Paso 1: Confirmar que el dataset no cambió

**Por qué**: entrenar con archivos distintos de los que registraste invalida todo lo que sigue.

```bash
cd ~/code/vision
uv run python -c "
import json
from pathlib import Path
from dataset import fingerprint
print(fingerprint(Path('datasets/v1')) == json.load(open('dataset_v1.json'))['sha256'])
"
# True
```

Si dice `False`, construye de nuevo el dataset con la misma semilla:
`uv run python dataset.py photos/export/v1 --version v1 --seed 0`.

## Paso 2: Apagar el envío de datos de uso

**Por qué**: Ultralytics envía por defecto estadísticas anónimas de uso. No incluyen tus fotos, pero no hacen falta.

```bash
cd ~/code/vision
uv run yolo settings sync=False | grep sync
# ✅ Updated 'sync=False'
#   "sync": false,
```

## Paso 3: Escribir el programa

**Por qué**: vas a entrenar varias veces cambiando una sola cosa. Un programa con variantes evita que cambies dos sin darte
cuenta. Crea `try_train.py`:

```python
"""Entrena variantes pequeñas en tu equipo para comparar.

Uso:
    uv run python try_train.py pretrained
"""

import sys
from pathlib import Path

from ultralytics import YOLO

BASE = "models/yolo26n.pt"
VARIANTS = {
    "check": {"start": BASE, "epochs": 1, "close_mosaic": 0},
    "pretrained": {"start": BASE},
    "frozen": {"start": BASE, "freeze": 10},
    "scratch": {"start": "yolo26n.yaml"},
    "cut": {"start": BASE, "epochs": 12},
    "few": {"start": BASE, "fraction": 0.16, "epochs": 120},
    "high_rate": {"start": BASE, "optimizer": "SGD", "lr0": 0.5},
}

if len(sys.argv) != 2 or sys.argv[1] not in VARIANTS:
    raise SystemExit(f"Uso: try_train.py {{{'|'.join(VARIANTS)}}}")
name = sys.argv[1]
options = {"epochs": 30, **VARIANTS[name]}
model = YOLO(options.pop("start"))
model.train(
    data="datasets/v1/data.yaml",
    imgsz=320,
    batch=16,
    seed=0,
    workers=2,
    # Una ruta absoluta: con una relativa, Ultralytics antepone runs/detect.
    project=str(Path("runs/try").resolve()),
    name=name,
    exist_ok=True,
    verbose=False,
    **options,
)
```

Hoy usas `check`. Las demás variantes son de las prácticas 02 y 03. Sin la opción `device`, Ultralytics usa la GPU si la
hay y, si no, la CPU: por eso el mismo programa sirve después en Colab.

- `{"epochs": 30, **VARIANTS[name]}` une dos diccionarios. Si la variante trae `epochs`, gana la suya.
- `close_mosaic: 0` deja activo el mosaico. Ultralytics lo apaga en las 10 últimas épocas, y con una sola no lo verías.
- `imgsz=320` reduce el trabajo a la cuarta parte frente a 640. Aquí comparas; el modelo bueno se entrena después.
- `.pt` trae pesos aprendidos. `.yaml` solo describe las capas: los pesos empiezan al azar.

## Paso 4: Entrenar una época

```bash
cd ~/code/vision
uv run python try_train.py check
# ...
# Transferred 696/708 items from pretrained weights
# train: Scanning .../datasets/v1/labels/train... 50 images, 5 backgrounds, 0 corrupt
# val: Scanning .../datasets/v1/labels/val... 20 images, 2 backgrounds, 0 corrupt
# ...
# 1 epochs completed in 0.001 hours.
```

**Verifica** tres números en la salida:

| Busca | Debe decir |
|---|---|
| `images` | Las fotos de train y de val que tiene `dataset_v1.json` |
| `backgrounds` | Solo tus fotos sin objetos. Si son todas, no encuentra las etiquetas |
| `corrupt` | 0 |

Ultralytics puede avisar que hay una versión nueva y sugerir un comando para actualizar. **Ignóralo**: tu versión está fijada
en `pyproject.toml`.

## Paso 5: Mirar lo que ve la red

**Por qué**: si las cajas están corridas aquí, el modelo aprende mal y ningún número te dirá la causa.

```bash
cd ~/code/vision
explorer.exe runs\\try\\check   # Windows con WSL2
xdg-open runs/try/check         # Linux
```

Abre `train_batch0.jpg`. Verás tus fotos recortadas, unidas en mosaicos y con colores alterados: es el aumento de datos.
Comprueba que:

- Cada caja sigue rodeando su objeto.
- El número de cada caja es el de su clase en `datasets/v1/data.yaml`.
- Tus objetos **se siguen reconociendo**. Si a 320 píxeles tú no los distingues, la red tampoco.

## Paso 6: Guardar tu trabajo

```bash
cd ~/code/vision
git add try_train.py
git commit -m "feat: add small training variants"
git status --short
```

La última orden no imprime nada: `runs/` está en `.gitignore`.

## ✅ Resultado

- [ ] Las cantidades de fotos coinciden con mi dataset y hay 0 corruptas
- [ ] Vi mis cajas bien puestas en `train_batch0.jpg`
- [ ] Sé qué sesiones están en val y no las he mezclado

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `Dataset 'datasets/v1/data.yaml' ... not found` | No estás en `~/code/vision` | `cd ~/code/vision` |
| `No labels found` | Falta `labels/` o tiene otros nombres | Construye el dataset de nuevo |
| El proceso termina con `Killed` | Falta memoria RAM | Cierra programas y usa `batch=8` |
| Tarda más de 5 minutos | Equipo lento, o batería en modo ahorro | Conéctalo a la corriente. Las prácticas 02 y 03 también puedes hacerlas en Colab |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Anexo — Runpod, opcional y de pago](../1-teoria/06-anexo-runpod.md) | [Práctica 02 — Comparar puntos de partida](02-comparar-puntos-de-partida.md) |
