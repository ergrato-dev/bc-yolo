# Práctica 01 — Capturar y limpiar

> Ochenta fotos en ocho sesiones. Tu programa las endereza, les quita los metadatos y detecta las repetidas.

**Tiempo estimado**: 1 h 15 min

## 🎯 Qué vas a conseguir

- Al menos 80 fotos en 8 sesiones, en `photos/raw`
- Una copia limpia en `photos/clean`, con la sesión en el nombre

## 📋 Antes de empezar

Lee [Qué hace bueno un dataset](../1-teoria/01-que-hace-bueno-un-dataset.md) y
[Privacidad de las fotos](../1-teoria/02-privacidad-de-las-fotos.md). Actualiza el material:

```bash
cd ~/code/bc-yolo
git pull
```

## Paso 1: Planear las sesiones

**Por qué**: sin plan terminas con 80 fotos de la misma mesa. Escribe ocho combinaciones de lugar y momento. Por
ejemplo: `cocina_dia`, `cocina_noche`, `escritorio_dia`, `escritorio_noche`, `sala_dia`, `sala_noche`,
`taller_dia` y `taller_noche`.

Los nombres llevan minúsculas sin tilde, números y un solo `_` entre palabras. Crea una carpeta por sesión,
cambiando los nombres por los tuyos:

```bash
cd ~/code/vision
mkdir -p photos/raw/cocina_dia photos/raw/cocina_noche photos/raw/escritorio_dia photos/raw/escritorio_noche
mkdir -p photos/raw/sala_dia photos/raw/sala_noche photos/raw/taller_dia photos/raw/taller_noche
ls photos/raw
```

Debe listar ocho carpetas.

## Paso 2: Tomar las fotos

**Por qué**: cada sesión irá completa a entrenamiento o a examen. Si le falta una clase, el reparto puede fallar.

En cada sesión toma unas 10 fotos:

- **Todas tus clases** aparecen en cada sesión, solas y juntas
- Una foto sin ninguna de tus clases
- Cambia la distancia y el ángulo entre una foto y la siguiente
- En JPG o PNG, sin personas, reflejos, placas ni documentos

No reutilices los recortes de la semana 03: un solo objeto que llena la foto no enseña a buscar.

Copia cada tanda a su carpeta. En Windows, este comando las abre:

```bash
cd ~/code/vision
explorer.exe photos\\raw
```

**Verifica** la cantidad por sesión:

```bash
cd ~/code/vision
for folder in photos/raw/*/; do echo "$folder $(ls "$folder" | wc -l)"; done
```

## Paso 3: Escribir el programa de limpieza

**Por qué**: los metadatos se borran con un programa, no con cuidado. Crea `clean_photos.py`:

```python
"""Prepara las fotos crudas para etiquetar.

Uso:
    uv run python clean_photos.py

Lee photos/raw, con una carpeta por sesión, y deja en photos/clean una copia
sin metadatos llamada sesion__foto.jpg. Vacía photos/clean en cada ejecución.
"""

import hashlib
import re
from pathlib import Path

from PIL import Image, ImageOps

from detect import find_images

RAW_DIR = Path("photos/raw")
CLEAN_DIR = Path("photos/clean")
MAX_SIDE = 1600


def clean(path: Path) -> Image.Image:
    """Endereza la foto, la reduce y conserva solo sus píxeles."""
    with Image.open(path) as photo:
        image = ImageOps.exif_transpose(photo).convert("RGB")
    image.thumbnail((MAX_SIDE, MAX_SIDE))
    # Una imagen nueva no hereda ubicación, fecha ni modelo del teléfono.
    result = Image.new("RGB", image.size)
    result.paste(image)
    return result


def main() -> None:
    sessions = sorted(path for path in RAW_DIR.glob("*") if path.is_dir())
    if not sessions:
        raise SystemExit(f"No hay sesiones en {RAW_DIR}")
    for session in sessions:
        # El doble guion bajo separa la sesión de la foto: no puede ir en el nombre.
        if not re.fullmatch(r"[a-z0-9]+(_[a-z0-9]+)*", session.name):
            raise SystemExit(f"Cambia el nombre de {session}: usa minúsculas sin tilde, números y _")

    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    for old in CLEAN_DIR.glob("*.jpg"):
        old.unlink()

    seen = {}
    for session in sessions:
        saved = 0
        for path in find_images(session):
            image = clean(path)
            pixels = hashlib.sha256(image.tobytes()).hexdigest()
            if pixels in seen:
                print(f"repetida, no se copia: {path} es igual a {seen[pixels]}")
                continue
            # Label Studio cambia espacios y paréntesis: así el nombre es igual en los dos lados.
            stem = re.sub(r"[^A-Za-z0-9_-]+", "_", path.stem)
            target = CLEAN_DIR / f"{session.name}__{stem}.jpg"
            if target.exists():
                raise SystemExit(f"Dos fotos terminan en {target}: cambia el nombre de {path}")
            image.save(target, quality=92)
            seen[pixels] = path
            saved += 1
        print(f"{session.name}: {saved} fotos")
    print(f"total: {len(seen)} fotos en {CLEAN_DIR}")


if __name__ == "__main__":
    main()
```

- `ImageOps.exif_transpose` gira los píxeles según la orientación guardada.
- `thumbnail` reduce la foto a 1600 píxeles en su lado mayor. YOLO la reduce a 640: guardar 4000 solo gasta
  disco.
- La **huella** SHA-256 de los píxeles es igual solo si las dos fotos son idénticas. Dos fotos parecidas no se
  detectan: esas las revisas tú.

```bash
cd ~/code/vision
uv run python clean_photos.py
# repetida, no se copia: photos/raw/cocina_dia/copia.jpg es igual a photos/raw/cocina_dia/01.jpg
# cocina_dia: 10 fotos
# cocina_noche: 10 fotos
# escritorio_dia: 10 fotos
# escritorio_noche: 10 fotos
# sala_dia: 10 fotos
# sala_noche: 10 fotos
# taller_dia: 10 fotos
# taller_noche: 10 fotos
# total: 80 fotos en photos/clean
```

Las salidas de esta semana vienen de una prueba con 80 dibujos. La primera línea aparece porque se copió una foto a
propósito.

## Paso 4: Comprobar que no queda nada

**Por qué**: una limpieza que no se comprueba es una suposición.

```bash
cd ~/code/vision
uv run python -c "
from pathlib import Path
from PIL import Image
for path in sorted(Path('photos/clean').glob('*.jpg')):
    with Image.open(path) as photo:
        if photo.getexif():
            print('con metadatos:', path)
print('revisión terminada')
"
# revisión terminada
```

Ahora abre `photos/clean` en vista de miniaturas y **mira todas las fotos** una por una. Busca personas, reflejos y
documentos, fotos casi iguales y fotos giradas. Si una no sirve, borra el original de `photos/raw` y ejecuta de nuevo
`clean_photos.py`: la carpeta limpia se vuelve a crear.

## Paso 5: Guardar tu trabajo

**Por qué**: el dataset que armarás tampoco debe ir a git. Agrega su carpeta a `.gitignore`:

```bash
cd ~/code/vision
echo 'datasets/' >> .gitignore
git add .gitignore clean_photos.py
git commit -m "feat: clean photos before labeling"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Hay al menos 80 fotos de 8 sesiones en `photos/clean`
- [ ] Miré todas las fotos
- [ ] Ninguna conserva metadatos

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `Cambia el nombre de ...` | La carpeta tiene tildes, mayúsculas, espacios o `__` | Renómbrala: `mv "photos/raw/Cocina Día" photos/raw/cocina_dia` |
| `Dos fotos terminan en ...` | `a.jpg` y `a.png` en la misma sesión | Cambia el nombre de una |
| Una sesión muestra 0 fotos | Son HEIC | En el iPhone: **Ajustes > Cámara > Formatos > El más compatible** |
| `UnidentifiedImageError` | El archivo se copió incompleto | Cópialo de nuevo |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Formato YOLO y particiones](../1-teoria/05-formato-yolo-y-particiones.md) | [Práctica 02 — Label Studio en Docker](02-label-studio-en-docker.md) |
