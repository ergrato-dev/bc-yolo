# Práctica 04 — Leer y comparar etiquetas

> Primero dibujas lo que exportaste para confirmar que nada se movió. Después descubres si coincides contigo.

**Tiempo estimado**: 45 min

## 🎯 Qué vas a conseguir

- `yolo_export.py`, que lee cualquier exportación de Label Studio
- Las cajas dibujadas sobre tus fotos
- Una medida de la consistencia de tu guía

## 📋 Antes de empezar

Termina la [práctica 03](03-etiquetar-un-piloto.md) y lee
[Formato YOLO y particiones](../1-teoria/05-formato-yolo-y-particiones.md). Usas `geometry.py` de la semana 02 y
`boxes.py` de la 04.

## Paso 1: Leer la exportación

**Por qué**: Label Studio cambia los nombres: `cocina_dia__01.jpg` pasa a `2929cb23-cocina_dia__01`. Tu lector quita ese
comienzo y traduce los números a nombres de clase. Crea `yolo_export.py`:

```python
"""Lee una exportación YOLO de Label Studio ya descomprimida."""

from pathlib import Path


def parse_line(line, classes):
    """Convierte "1 0.5 0.5 0.2 0.3" en ("cuaderno", (0.5, 0.5, 0.2, 0.3))."""
    number, *values = line.split()
    if len(values) != 4:
        raise ValueError(f"se esperaban 5 datos y hay {len(values) + 1}: {line!r}")
    return classes[int(number)], tuple(float(value) for value in values)


def read_export(folder):
    """Devuelve {foto: [(clase, (cx, cy, w, h)), ...]}. Una foto sin objetos tiene lista vacía."""
    folder = Path(folder)
    if not (folder / "classes.txt").is_file():
        raise SystemExit(f"{folder} no es una exportación YOLO: falta classes.txt")
    classes = (folder / "classes.txt").read_text(encoding="utf-8").splitlines()
    photos = {}
    for path in sorted((folder / "labels").glob("*.txt")):
        # Label Studio antepone 8 caracteres y un guion al nombre de la foto.
        name = path.stem.split("-", 1)[1] + ".jpg"
        lines = path.read_text(encoding="utf-8").splitlines()
        photos[name] = [parse_line(line, classes) for line in lines]
    return dict(sorted(photos.items()))
```

`number, *values = line.split()` guarda el primer dato en `number` y el resto en la lista `values`.

## Paso 2: Dibujar las cajas

**Por qué**: un archivo con números correctos y cajas corridas parece válido. Solo lo notas mirando. Crea
`draw_labels.py`:

```python
"""Dibuja las etiquetas de una exportación sobre las fotos limpias."""

import sys
from collections import Counter
from pathlib import Path

import cv2

from geometry import yolo_to_xyxy
from yolo_export import read_export

photos = read_export(sys.argv[1])
output = Path("output/labels")
output.mkdir(parents=True, exist_ok=True)
for name, boxes in photos.items():
    image = cv2.imread(f"photos/clean/{name}")
    if image is None:
        raise SystemExit(f"No está photos/clean/{name}")
    height, width = image.shape[:2]
    for number, (class_name, box) in enumerate(boxes, start=1):
        x1, y1, x2, y2 = (round(value) for value in yolo_to_xyxy(box, width, height))
        cv2.rectangle(image, (x1, y1), (x2, y2), (255, 166, 88), 4)
        # cv2.putText no dibuja tildes: la foto lleva un número y la terminal, el nombre.
        cv2.putText(image, str(number), (x1 + 8, y1 + 40), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (255, 166, 88), 3)
    cv2.imwrite(str(output / name), image)
    print(f"{name}: {', '.join(f'{i} {box[0]}' for i, box in enumerate(boxes, start=1)) or 'sin objetos'}")

print(f"{len(photos)} fotos,", dict(Counter(class_name for boxes in photos.values() for class_name, _ in boxes)))
```

```bash
cd ~/code/vision
uv run python draw_labels.py photos/export/pilot
# cocina_dia__01.jpg: 1 cuaderno, 2 cuaderno
# cocina_dia__06.jpg: 1 cinta métrica, 2 cinta métrica
# ...
# taller_noche__06.jpg: 1 taza
# 16 fotos, {'cuaderno': 9, 'cinta métrica': 9, 'taza': 13}
```

**Verifica**: abre las imágenes de `output/labels`. Cada caja rodea su objeto y su número corresponde a la clase que
muestra la terminal.

## Paso 3: Etiquetar otra vez

**Por qué**: si tu guía es clara, el segundo intento se parece al primero. Descansa un rato, o pídele a un compañero que
etiquete con tu guía. Sin abrir el piloto:

1. Crea otro proyecto en Label Studio, `vision-repeat`, con las mismas fotos de `photos/pilot` y la misma configuración.
2. Etiqueta todo y exporta en formato **YOLO**.
3. Guarda el archivo como `photos/export/repeat.zip` y descomprímelo:

```bash
cd ~/code/vision
uv run python -m zipfile -e photos/export/repeat.zip photos/export/repeat
ls photos/export/repeat/labels | wc -l
# 16
```

## Paso 4: Medir la coincidencia

Crea `agreement.py`:

```python
"""Compara dos etiquetados de las mismas fotos.

Uso:
    uv run python agreement.py photos/export/v1 photos/export/repeat
"""

import json
import sys
from pathlib import Path

from boxes import iou_matrix
from geometry import yolo_to_xyxy
from yolo_export import read_export

MIN_IOU = 0.5


def match(first, second):
    """Empareja cajas de la misma clase, de mayor a menor IoU. Devuelve los IoU de las parejas."""
    if not first or not second:
        return []
    # Las proporciones entre 0 y 1 bastan: el IoU no depende del tamaño de la foto.
    table = iou_matrix(
        [yolo_to_xyxy(box, 1, 1) for _, box in first], [yolo_to_xyxy(box, 1, 1) for _, box in second]
    )
    pairs = [
        (table[i, j], i, j)
        for i, (class_a, _) in enumerate(first)
        for j, (class_b, _) in enumerate(second)
        if class_a == class_b and table[i, j] >= MIN_IOU
    ]
    used_first, used_second, ious = set(), set(), []
    for iou, i, j in sorted(pairs, reverse=True):
        if i not in used_first and j not in used_second:
            used_first.add(i)
            used_second.add(j)
            ious.append(float(iou))
    return ious


def main():
    if len(sys.argv) != 3:
        raise SystemExit("Uso: agreement.py EXPORTACION_1 EXPORTACION_2")
    first, second = read_export(sys.argv[1]), read_export(sys.argv[2])
    common = sorted(first.keys() & second.keys())
    if not common:
        raise SystemExit("Las dos exportaciones no comparten ninguna foto")
    ious, unmatched = [], 0
    for name in common:
        found = match(first[name], second[name])
        alone = len(first[name]) + len(second[name]) - 2 * len(found)
        ious += found
        unmatched += alone
        if alone or min(found, default=1) < 0.8:
            print(f"revisa {name}: sin pareja {alone}, IoU {[round(iou, 2) for iou in found]}")
    mean = sum(ious) / len(ious) if ious else 0.0
    result = {"photos": len(common), "pairs": len(ious), "unmatched": unmatched, "mean_iou": round(mean, 3)}
    Path("output/agreement.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"fotos {len(common)}, parejas {len(ious)}, sin pareja {unmatched}, IoU medio {mean:.2f}")


if __name__ == "__main__":
    main()
```

`match` arma todas las parejas posibles de la misma clase y las acepta de mayor a menor IoU. Cada caja se usa una sola vez.
En la semana 07 repites esta idea para comparar al modelo contigo.

```bash
cd ~/code/vision
uv run python agreement.py photos/export/pilot photos/export/repeat
# revisa cocina_dia__06.jpg: sin pareja 1, IoU [0.81]
# revisa cocina_noche__01.jpg: sin pareja 0, IoU [0.58]
# revisa escritorio_dia__06.jpg: sin pareja 0, IoU [0.87, 0.77]
# revisa escritorio_noche__01.jpg: sin pareja 0, IoU [0.89, 0.83, 0.7]
# revisa escritorio_noche__06.jpg: sin pareja 0, IoU [0.86, 0.83, 0.77]
# revisa sala_dia__06.jpg: sin pareja 0, IoU [0.91, 0.76]
# revisa sala_noche__01.jpg: sin pareja 0, IoU [0.8]
# revisa sala_noche__06.jpg: sin pareja 0, IoU [0.86, 0.72, 0.69]
# revisa taller_noche__01.jpg: sin pareja 0, IoU [0.81, 0.75]
# revisa taller_noche__06.jpg: sin pareja 0, IoU [0.8]
# fotos 16, parejas 30, sin pareja 1, IoU medio 0.83
```

En esta prueba se desplazaron las cajas al azar y se borró una a propósito. `agreement.py` la encontró: en
`cocina_dia__06.jpg` hay una caja sin pareja.

## Paso 5: Corregir la guía

Abre en Label Studio cada foto que diga `revisa` y busca la causa:

- **Sin pareja**: olvidaste un objeto, o dudaste si contaba. Agrega o aclara la regla.
- **IoU bajo**: los bordes cambian. Aclara qué entra en la caja: el asa, la sombra, el cable.

Completa la sección **Consistencia** de `labeling_guide.md` con el resultado. Si el IoU medio no llega a 0,8 o quedan
varias cajas sin pareja, corrige la guía, vuelve a etiquetar `vision-repeat` y mide otra vez. Con objetos muy pequeños,
0,7 puede ser lo máximo: explica por qué.

## Paso 6: Guardar tu trabajo

```bash
cd ~/code/vision
git add yolo_export.py draw_labels.py agreement.py labeling_guide.md
git commit -m "feat: read YOLO labels and measure agreement"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Las cajas dibujadas coinciden con los objetos
- [ ] Tengo un IoU medio y sé qué fotos lo bajan
- [ ] Mi guía cambió por algo que medí

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `falta classes.txt` | La carpeta quedó dentro de otra, o exportaste otro formato | Revisa con `ls` y exporta **YOLO** |
| `No está photos/clean/...` | Borraste o renombraste la foto después de subirla | Vuelve a crear el proyecto con las fotos actuales |
| `IndexError: list index out of range` al leer | El archivo no viene de Label Studio | `split("-", 1)` necesita el comienzo que agrega |
| Ninguna pareja | Las clases se llaman distinto en cada proyecto | Usa la misma configuración en los dos |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 03 — Etiquetar un piloto](03-etiquetar-un-piloto.md) | [Proyecto — Dataset v1](../3-proyecto/README.md) |
