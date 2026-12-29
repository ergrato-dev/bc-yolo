# Práctica 03 — Buscar con palabras

> Escribes `yellow box` y aparecen tus cintas métricas. Escribes `tape measure` y no aparece ninguna.

**Tiempo estimado**: 45 min

## 🎯 Qué vas a conseguir

- YOLOE funcionando en tu equipo, con versiones fijas
- `open_vocab.py`, que mide sus aciertos contra tus etiquetas

## 📋 Antes de empezar

- Lee [Vocabulario abierto](../1-teoria/03-vocabulario-abierto.md)
- Deja libres 300 MB de disco

## Paso 1: Instalar el lector de texto

**Por qué**: YOLOE necesita la librería `clip` para convertir tus frases en números. Si falta, Ultralytics intenta instalarla él mismo, sin versión
fija. Hazlo tú antes.

```bash
cd ~/code/vision
uv add --group labeling "clip @ git+https://github.com/ultralytics/CLIP@90b7aac257b617c8fe7c17bffe4196b8bc9fd26a"
#  + clip==1.0 (from git+https://github.com/ultralytics/CLIP@90b7aac257b617c8fe7c17bffe4196b8bc9fd26a)
#  + ftfy==6.3.1
#  + regex==2026.12.10
#  + tqdm==4.70.2
#  + wcwidth==0.9.6
```

- `clip` no viene del índice de paquetes, sino de GitHub. El texto largo después de `@` es un **commit** exacto: si mañana alguien cambia el
  repositorio, tú sigues recibiendo este.
- `--group labeling` lo guarda en un **grupo de dependencias**: herramientas que usas para etiquetar y que tu programa final no necesita.

No uses `uv run --with` para esto: en la prueba empezó a descargar varios GB de PyTorch con CUDA. El grupo aprovecha el que ya tienes.

## Paso 2: Descargar los pesos

```bash
cd ~/code/vision
URL=https://github.com/ultralytics/assets/releases/download/v8.4.0
curl -fL "$URL/yoloe-26s-seg.pt" -o models/yoloe-26s-seg.pt
curl -fL "$URL/mobileclip2_b.ts" -o models/mobileclip2_b.ts
sha256sum --check <<'END'
48f24206bc8680d60cbbfa296b0140da849669b9515058b72f5a945142df0654  models/yoloe-26s-seg.pt
35d7f213e4d75f38514e4656ad3cb91158bd33e3805d8ac349f23b186f66982f  models/mobileclip2_b.ts
END
# models/yoloe-26s-seg.pt: OK
# models/mobileclip2_b.ts: OK
```

El primero es el detector, de 31 MB. El segundo, el codificador de texto, de 254 MB. Si alguno dice `FAILED`, bórralo y descárgalo otra vez.

## Paso 3: Medir contra tus etiquetas

**Por qué**: las fotos con cajas bonitas convencen a cualquiera. Tú tienes etiquetas: úsalas.

Crea `open_vocab.py`:

```python
"""Busca tus clases con palabras y compara el resultado con tus etiquetas de val.

Uso:
    uv run --group labeling python open_vocab.py --prompt "taza=white cup" --prompt "cuaderno=blue book"
"""

import argparse
import contextlib
import shutil
from pathlib import Path

import cv2
from ultralytics import YOLO

from classifier import read_classes
from metrics import match_photo
from predictions import read_truths, val_photos

WEIGHTS = Path("models/yoloe-26s-seg.pt")
OUTPUT = Path("output/open_vocab")


def read_prompts(texts, classes):
    """Convierte ["taza=white cup"] en {"white cup": "taza"}."""
    prompts = {}
    for text in texts:
        name, _, phrase = text.partition("=")
        if name not in classes or not phrase:
            raise SystemExit(f"{text}: escribe clase=frase, con una clase de {', '.join(classes)}")
        prompts[phrase] = name
    return prompts


def main():
    parser = argparse.ArgumentParser(description="Detecta con palabras")
    parser.add_argument("--prompt", action="append", required=True, metavar="CLASE=FRASE")
    parser.add_argument("--data", type=Path, default=Path("datasets/v1"))
    parser.add_argument("--conf", type=float, default=0.25)
    args = parser.parse_args()

    prompts = read_prompts(args.prompt, read_classes())
    model = YOLO(WEIGHTS)
    # Ultralytics busca el codificador de texto en la carpeta actual y, si no está, lo descarga.
    with contextlib.chdir("models"):
        model.set_classes(list(prompts))

    truths = read_truths(args.data)
    counts = {name: [0, 0, 0] for name in prompts.values()}  # objetos, aciertos, falsos
    shutil.rmtree(OUTPUT, ignore_errors=True)
    OUTPUT.mkdir(parents=True)
    for path in val_photos(args.data):
        result = model.predict(cv2.imread(str(path)), conf=args.conf, verbose=False)[0]
        cv2.imwrite(str(OUTPUT / path.name), result.plot(masks=False))
        found = [
            (prompts[result.names[int(box.cls)]], float(box.conf), tuple(box.xyxy[0].tolist())) for box in result.boxes
        ]
        for name, row in counts.items():
            real = [item for item in truths[path.name] if item[0] == name]
            mine = [item for item in found if item[0] == name]
            hits = sum(index is not None for index in match_photo(mine, real))
            row[0] += len(real)
            row[1] += hits
            row[2] += len(mine) - hits
    for name, (total, hits, false) in counts.items():
        print(f"{name:<16} objetos {total:>3}  aciertos {hits:>3}  falsos {false:>3}")
    print(f"fotos en {OUTPUT}")


if __name__ == "__main__":
    main()
```

- `set_classes` pasa tus frases por el codificador y las deja como clases del modelo.
- `contextlib.chdir` cambia de carpeta solo durante esa línea, para que Ultralytics encuentre `mobileclip2_b.ts` y no lo descargue otra vez.
- Puedes dar dos frases a la misma clase: repite `--prompt`.

Empieza con el nombre de cada objeto en inglés:

```bash
cd ~/code/vision
uv run --group labeling python open_vocab.py --prompt "cinta métrica=tape measure" --prompt "cuaderno=notebook" --prompt "taza=mug"
# cinta métrica    objetos  16  aciertos   0  falsos   0
# cuaderno         objetos   7  aciertos   0  falsos   0
# taza             objetos  14  aciertos   0  falsos   0
# fotos en output/open_vocab
```

Cero. Las fotos de la prueba son dibujos. Con las tuyas espera otro resultado.

## Paso 4: Cambiar las palabras

Describe lo que se ve, y baja la confianza:

```bash
cd ~/code/vision
uv run --group labeling python open_vocab.py --conf 0.05 --prompt "cinta métrica=yellow box" --prompt "cuaderno=blue book" --prompt "taza=white cup"
# cinta métrica    objetos  16  aciertos  14  falsos   0
# cuaderno         objetos   7  aciertos   0  falsos   0
# taza             objetos  14  aciertos   0  falsos   0
# fotos en output/open_vocab
```

Prueba **como máximo tres** frases por clase y anota todas en `data_report.md`, también las que fallaron.

**Verifica** abriendo `output/open_vocab`: ¿los aciertos tienen la caja bien ajustada?

## Paso 5: Decidir

Responde en `data_report.md`: ¿lo usarías para proponer cajas de tus fotos nuevas? En la prueba, no: dos de las tres clases no aparecen. Las
fotos del proyecto se etiquetan a mano, y son pocas.

```bash
cd ~/code/vision
git add open_vocab.py pyproject.toml uv.lock
git commit -m "feat: measure an open vocabulary detector"
```

## ✅ Resultado

- [ ] Las dos huellas respondieron `OK`
- [ ] Medí al menos dos frases por clase
- [ ] Decidí con números si me sirve para proponer cajas

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `No module named 'clip'` | Faltó `--group labeling` | Repite el comando con el grupo |
| Empieza a descargar `mobileclip2_b.ts` | No está en `models` | Detén con Ctrl+C y repite el paso 2 |
| `escribe clase=frase` | La clase no está en `domain.toml`, o faltan comillas | Copia el nombre exacto, con tildes |
| `Killed` | Falta memoria | Cierra otros programas |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 02 — Detectar por recortes](02-detectar-por-recortes.md) | [Práctica 04 — Elegir qué etiquetar](04-elegir-que-etiquetar.md) |
