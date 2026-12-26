# Práctica 03 — Fotos difíciles

> Las mismas fotos con menos luz y menos nitidez. ¿Cuánto cae tu modelo?

**Tiempo estimado**: 30 min

## 🎯 Qué vas a conseguir

- `datasets/hard`, una versión difícil de val con las mismas etiquetas
- Cuánto pierde cada clase cuando empeora la imagen

## 📋 Antes de empezar

Termina la [práctica 02](02-la-curva-y-el-ap.md).

## Paso 1: Crear las fotos difíciles

**Por qué**: tus fotos de val se parecen a las de train. En uso real habrá poca luz y cámaras movidas. Oscurecer y desenfocar
no mueve los objetos, así que **las etiquetas siguen sirviendo**: no hay que etiquetar nada.

Crea `make_hard.py`:

```python
"""Crea datasets/hard: las fotos de val, más oscuras y borrosas, con las mismas etiquetas."""

import shutil
from pathlib import Path

import cv2

from predictions import val_photos

SOURCE, TARGET = Path("datasets/v1"), Path("datasets/hard")
LIGHT = 0.35

shutil.rmtree(TARGET, ignore_errors=True)
(TARGET / "images" / "val").mkdir(parents=True)
shutil.copytree(SOURCE / "labels" / "val", TARGET / "labels" / "val")
for path in val_photos(SOURCE):
    image = cv2.convertScaleAbs(cv2.imread(str(path)), alpha=LIGHT)
    size = max(image.shape) // 100 | 1  # GaussianBlur exige un número impar
    cv2.imwrite(str(TARGET / "images" / "val" / path.name), cv2.GaussianBlur(image, (size, size), 0))

# Ultralytics exige la clave train aunque solo se mida: apunta a las mismas fotos.
names = (SOURCE / "data.yaml").read_text(encoding="utf-8").split("names:")[1]
(TARGET / "data.yaml").write_text("train: images/val\nval: images/val\nnames:" + names, encoding="utf-8")
print(f"{len(val_photos(TARGET))} fotos en {TARGET}")
```

- `LIGHT = 0.35` deja el 35 % de la luz.
- `| 1` convierte un número par en el impar siguiente.

```bash
cd ~/code/vision
uv run python make_hard.py
# 20 fotos en datasets/hard
```

**Verifica**: abre una foto de `datasets/hard/images/val`. Tú todavía reconoces los objetos. Si no, sube `LIGHT` a 0.5: una foto
que nadie entiende no mide nada.

Es una imitación. No reemplaza fotos tomadas de noche, que además tienen ruido y otros colores.

## Paso 2: Medir otra vez

Escribe antes tu predicción: ¿qué clase caerá más? Después:

```bash
cd ~/code/vision
uv run python score.py models/v1.pt datasets/hard | tail -n 6
```

```text
clase              AP50  AP50-95
cinta métrica     0.607    0.535
cuaderno          0.856    0.831
taza              1.000    0.922
mAP (tuyo)        0.821    0.763
mAP Ultralytics   0.818    0.759
```

## Paso 3: Interpretar

En el ejemplo:

- El mAP50 baja de 1,000 a 0,821. El modelo perfecto no era perfecto: **val era fácil**.
- La caída no es pareja. La taza sigue en 1,000 y la cinta métrica pierde casi 0,4.
- Aquí las dos cuentas ya no son idénticas: 0,821 y 0,818. Son las causas de la práctica 02.

Con tus números, responde en una frase cada una:

- ¿Qué clase cayó más? ¿Acertaste?
- ¿Tu sistema va a trabajar en esas condiciones? Si no, esta caída no es urgente.

**No entrenes con `datasets/hard`.** Son las fotos de val: el modelo se sabría las respuestas.

## Paso 4: Guardar tu trabajo

```bash
cd ~/code/vision
git add make_hard.py
git commit -m "feat: build a harder validation set"
git status --short
```

La última orden no imprime nada: `datasets/` está en `.gitignore`.

## ✅ Resultado

- [ ] Tengo la nota de cada clase en `v1` y en `hard`
- [ ] Explico por qué no hizo falta etiquetar de nuevo
- [ ] Sé qué clase es la más frágil

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| Todas las clases quedan en 0 | Demasiado oscuro para tus fotos | Sube `LIGHT` a 0.5 y repite |
| Nada cambia | Tus fotos de train ya tenían poca luz | Buena señal. Prueba con 0.25 y anótalo |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 02 — La curva y el AP](02-la-curva-y-el-ap.md) | [Práctica 04 — Elegir un umbral](04-elegir-un-umbral.md) |
