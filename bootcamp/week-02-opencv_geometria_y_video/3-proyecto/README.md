# Proyecto — Visor de detecciones

> La semana pasada procesabas carpetas de fotos. Ahora tu sistema acepta una foto, un video o una
> cámara, y deja un registro que otros programas pueden leer.

**Tiempo estimado**: 2 h 30 min

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Un programa, `viewer.py`, que dibuja las detecciones sobre una foto, un video o una cámara y guarda una
línea de datos por cada fotograma procesado.

## 📦 Qué añade esta semana

| Archivo | Qué es | Quién lo usa después |
|---|---|---|
| `geometry.py` | Letterbox y conversión de cajas | Semanas 05 y 13 |
| `viewer.py` | Visor de foto, video y cámara | Semana 12: se le agregan identidades |
| `output/domain.jsonl` | Detecciones por fotograma | Semana 12: conteo y permanencia |

**JSONL** es un archivo con un JSON completo por línea. Si el programa se corta a la mitad, las líneas
ya escritas siguen sirviendo. Un JSON único quedaría dañado.

```json
{"frame": 3, "time_s": 0.1, "detections": [{"class_name": "bus", "confidence": 0.81, "box": [4, 229, 637, 640]}]}
```

## ✅ Requisitos verificables

- Las pruebas de geometry.py pasan
- letterbox no deforma una foto vertical
- git ignora la carpeta videos
- videos/domain.mp4 dura al menos 5 segundos
- viewer.py no tiene TODO pendientes
- viewer.py procesa una foto
- viewer.py procesa el video del dominio cada 3 fotogramas
- domain.jsonl tiene solo fotogramas múltiplos de 3, en orden y con cajas dentro de la imagen
- El video anotado tiene los mismos fotogramas que el original
- viewer.py explica el error si el archivo no existe
- video_report.md no tiene ningún PENDIENTE

## 🚦 Paso a paso

### Paso 1: Copiar los archivos iniciales

```bash
cd ~/code/vision
STARTER=~/code/bc-yolo/bootcamp/week-02-opencv_geometria_y_video/3-proyecto/starter
cp "$STARTER/viewer.py" "$STARTER/video_report.md" .
```

`viewer.py` reutiliza funciones de `detect.py` y `geometry.py`: los tres deben estar en la misma
carpeta. La función `main` ya comprueba que el archivo exista y decide si es foto, video o cámara.

### Paso 2: Grabar el video de tu dominio

Graba **entre 5 y 20 segundos** y guárdalo como `~/code/vision/videos/domain.mp4`:

- A 1080p o menos y 30 fps. Un video 4K solo hace más lento el proceso.
- Con al menos una clase de tu ficha que exista en COCO, y con movimiento: mueve la cámara o el objeto.
- Sin personas, placas ni documentos, y sin sonido de conversaciones.
- Si tu celular guarda `.mov`, conviértelo con VLC: **Medio > Convertir**, perfil **Video - H.264 + MP3
  (MP4)**. Cambiar la extensión a mano no convierte el archivo.

**Verifica** que OpenCV lo lee:

```bash
cd ~/code/vision
uv run python -c "import cv2; c = cv2.VideoCapture('videos/domain.mp4'); print(c.isOpened(), c.get(cv2.CAP_PROP_FPS), c.read()[1].shape)"
# True 30.0 (1080, 1920, 3)
```

Los números dependen de tu video. Lo importante es que empiece por `True`.

### Paso 3: Completar viewer.py

Complétalo en orden y borra cada `raise NotImplementedError`:

| TODO | Función | Te ayuda |
|:--:|---|---|
| 1 | `detect_frame` | `to_records` de la semana 01 y `clip_box`. Convierte el resultado con `list()` |
| 2 | `draw_records` | `cv2.getTextSize` dice cuánto mide el texto. Usa ese tamaño para pintar el fondo |
| 3 | `process_video` | Prácticas 03 y 04. Guarda `records` fuera del ciclo para reutilizarlo |

Con los TODO 1 y 2 ya puedes probar una foto:

```bash
cd ~/code/vision
uv run python viewer.py photos/bus.jpg
# 1 imagen procesada, 5 detecciones
```

Con el TODO 3, un video. Prueba primero con pocos fotogramas:

```bash
cd ~/code/vision
uv run python viewer.py videos/domain.mp4 --max-frames 30
uv run python viewer.py videos/domain.mp4 --every 3
```

**Verifica**: abre `output/domain_view.mp4`. Dura lo mismo que el original y las cajas no parpadean
entre detecciones.

### Paso 4: Escribir el informe

Mira `output/domain_view.mp4` completo y llena `video_report.md`:

- Las medidas salen de la práctica 04, en tu equipo.
- Anota **tres fallos con su segundo**: un objeto que aparece y desaparece, una caja atrasada, una
  clase equivocada. Si no encuentras tres, di qué probaste para provocarlos.
- Justifica `--every` con dos razones: tiempo y movimiento.

### Paso 5: Comprobar y guardar

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 02
# ...
# 11/11 comprobaciones superadas.
```

Este comando procesa tu video completo: puede tardar un minuto o más.

```bash
cd ~/code/vision
git add viewer.py video_report.md
git commit -m "feat: add detection viewer for images and video"
git status --short
```

### Paso opcional: usar una cámara

```bash
cd ~/code/vision
uv run python viewer.py 0 --max-frames 150
```

`0` es la primera cámara del equipo. **En WSL2 normalmente no funciona**, porque Ubuntu no ve la cámara
de Windows, y verás `No se pudo abrir 0`. No es un error tuyo ni se evalúa.

## 🎨 Criterios de calidad

- Las etiquetas se leen, también cuando la caja toca el borde superior.
- `capture` y `writer` se cierran siempre.
- No hay fórmulas de cajas repetidas: salen de `geometry.py`.
- El informe explica los fallos con lo que se ve en el video.

## 💡 Adaptación a tu dominio

| Si en tu dominio... | Entonces |
|---|---|
| Los objetos no se mueven | Mueve la cámara despacio, como si inspeccionaras |
| Los objetos son muy rápidos | Usa `--every 1` y acepta que tarde más |
| Hay reflejos o vitrinas | Grábalos: son buenos fallos para el informe |

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `domain_view.mp4` casi vacío | Tamaño `(alto, ancho)` en el `VideoWriter` | Va `(ancho, alto)` |
| El video anotado es más corto | Escribes solo los fotogramas detectados | `writer.write` va fuera del `if` |
| Las cajas parpadean | Vacías `records` en cada vuelta | Conserva las últimas |
| `ImportError: cannot import name ... from 'detect'` | `detect.py` está incompleto | Termina el proyecto de la semana 01 |
| `can't open/read file` al abrir la foto anotada | La carpeta `output/` no existe | Ejecuta desde `~/code/vision` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 04 — Detectar en video](../2-practicas/04-detectar-en-video.md) | [Rúbrica de evaluación — Semana 02](../rubrica-evaluacion.md) |
