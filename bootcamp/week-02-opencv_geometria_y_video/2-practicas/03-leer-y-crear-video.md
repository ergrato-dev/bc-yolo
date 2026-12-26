# Práctica 03 — Leer y crear video

> Vas a fabricar un video, leerlo fotograma por fotograma y comprobar que no se perdió ninguno.

**Tiempo estimado**: 1 h

## 🎯 Qué vas a conseguir

- Un video de prueba igual para todos
- Leer sus propiedades y contar sus fotogramas
- Provocar y reconocer el error de tamaño al escribir

## 📋 Antes de empezar

Termina la [práctica 02](02-formatos-de-caja.md) y lee
[Qué es un video](../1-teoria/03-que-es-un-video.md). Para ver los resultados sirve
[VLC](https://www.videolan.org/vlc/), que es gratuito.

## Paso 1: Proteger los videos

**Por qué**: un video pesa mucho y puede mostrar personas. Antes de crear el primero, git debe
ignorar la carpeta.

```bash
cd ~/code/vision
mkdir -p videos
grep -qx 'videos/' .gitignore || echo 'videos/' >> .gitignore
```

La última línea busca `videos/` en `.gitignore` y lo agrega solo si no está.

**Verifica**:

```bash
cd ~/code/vision
git check-ignore videos/prueba.mp4
# videos/prueba.mp4
```

Que git imprima la ruta significa que la ignora.

## Paso 2: Crear un video

Crea `make_video.py`:

```python
"""Crea un video de prueba: una ventana que baja sobre la foto del bus."""

import cv2

FPS = 30
FRAMES = 90
SIZE = 640

image = cv2.imread("photos/bus.jpg")
if image is None:
    raise SystemExit("No se pudo leer photos/bus.jpg")

writer = cv2.VideoWriter("videos/pan.mp4", cv2.VideoWriter_fourcc(*"mp4v"), FPS, (SIZE, SIZE))
if not writer.isOpened():
    raise SystemExit("No se pudo crear videos/pan.mp4")

travel = image.shape[0] - SIZE
for index in range(FRAMES):
    top = round(travel * index / (FRAMES - 1))
    writer.write(image[top:top + SIZE, 85:85 + SIZE])

# Sin release el archivo queda sin índice y ningún reproductor lo abre.
writer.release()
print(f"videos/pan.mp4: {FRAMES} fotogramas, {FRAMES / FPS:.1f} s")
```

Cada fotograma es un recorte de 640 × 640 de la misma foto, un poco más abajo que el anterior. Parece
una cámara que baja.

```bash
cd ~/code/vision
uv run python make_video.py
# videos/pan.mp4: 90 fotogramas, 3.0 s
```

**Verifica**: ábrelo en VLC. En Windows:

```bash
cd ~/code/vision
explorer.exe videos
```

## Paso 3: Leerlo

Crea `read_video.py`:

```python
import cv2

capture = cv2.VideoCapture("videos/pan.mp4")
if not capture.isOpened():
    raise SystemExit("No se pudo abrir videos/pan.mp4")

fps = capture.get(cv2.CAP_PROP_FPS)
width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
declared = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
print(f"{width} x {height}, {fps:.0f} fps, {declared} fotogramas declarados")

count = 0
while True:
    ok, frame = capture.read()
    if not ok:
        break
    if count % 30 == 0:
        print(f"fotograma {count}: segundo {count / fps:.1f}, brillo medio {frame.mean():.0f}")
        cv2.imwrite(f"output/frame_{count:03d}.jpg", frame)
    count += 1

capture.release()
print("fotogramas leídos:", count)
```

`{count:03d}` escribe el número con tres cifras, `030`, para que los archivos queden en orden.

```bash
cd ~/code/vision
uv run python read_video.py
# 640 x 640, 30 fps, 90 fotogramas declarados
# fotograma 0: segundo 0.0, brillo medio 109
# fotograma 30: segundo 1.0, brillo medio 103
# fotograma 60: segundo 2.0, brillo medio 110
# fotogramas leídos: 90
```

**Verifica**: los declarados y los leídos coinciden. En un video de celular pueden diferir un poco: el
número que vale es el de los leídos.

## Paso 4: Provocar el error de tamaño

**Por qué**: es el fallo más desconcertante al escribir video, porque el programa termina "bien". En
`make_video.py` cambia `(SIZE, SIZE)` por `(SIZE, 480)` y ejecuta los dos programas:

```bash
cd ~/code/vision
uv run python make_video.py
uv run python read_video.py
```

El primero llena la terminal de advertencias `Failed to write frame` y aun así termina diciendo
`videos/pan.mp4: 90 fotogramas, 3.0 s`. No es verdad: el archivo no contiene ninguno, y el segundo
responde `No se pudo abrir videos/pan.mp4`. Tu mensaje final solo contaba las vueltas del ciclo.

**Devuelve `(SIZE, SIZE)`** y ejecuta de nuevo los dos.

**Verifica**: `read_video.py` vuelve a decir `fotogramas leídos: 90`.

## Paso 5: Guardar tu trabajo

```bash
cd ~/code/vision
git add .gitignore make_video.py read_video.py
git commit -m "feat: read and write video"
git status --short
```

## ✅ Resultado

- [ ] `videos/` está ignorada por git
- [ ] Leíste 90 fotogramas
- [ ] Viste el error de tamaño y lo corregiste

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `No se pudo crear videos/pan.mp4` | No existe la carpeta | Repite el paso 1 |
| El reproductor de Windows no lo abre | No tiene el códec | Usa VLC |
| `No se pudo abrir videos/pan.mp4` | El video quedó dañado en el paso 4 | Corrige el tamaño y créalo otra vez |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 02 — Formatos de caja](02-formatos-de-caja.md) | [Práctica 04 — Detectar en video](04-detectar-en-video.md) |
