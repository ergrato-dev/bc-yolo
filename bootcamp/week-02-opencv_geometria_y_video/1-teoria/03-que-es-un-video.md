# Qué es un video

> Para el modelo no existe el video: existen fotos, una tras otra. Todo lo demás, como la velocidad y
> el formato, lo manejas tú.

**Tiempo estimado**: 35 min

## 🎯 Objetivos

- Explicar fotograma, fps, contenedor y códec
- Convertir un número de fotograma en segundos
- Leer y escribir un video sin dejar archivos dañados

## 1. Fotogramas y fps

Un video es una secuencia de fotos llamadas **fotogramas** (*frames*). Los **fps** (*frames per
second*) dicen cuántos se muestran por segundo. Un celular suele grabar a 30.

```text
segundo = número de fotograma / fps
fotograma 45 a 30 fps = segundo 1,5
```

El primer fotograma es el 0. Guarda siempre el número de fotograma **y** los fps: sin los fps, el
número no dice cuándo ocurrió algo.

## 2. Contenedor y códec

Un minuto sin comprimir a 1080p y 30 fps ocuparía cerca de 11 GB. Por eso se comprime, y aparecen dos
conceptos que se confunden:

| Concepto | Qué es | Ejemplos |
|---|---|---|
| **Contenedor** | El archivo que empaqueta imagen, sonido y datos | `.mp4`, `.mov`, `.mkv` |
| **Códec** (*codec*) | El método de compresión de la imagen | H.264, H.265, MPEG-4 |

Dos archivos `.mp4` pueden usar códecs distintos. Por eso uno abre en tu reproductor y otro no.

OpenCV identifica el códec al escribir con un código de cuatro letras, el **fourcc**. En este bootcamp
usas `mp4v`, que viene incluido con `opencv-python`. Algunos navegadores no lo reproducen. VLC sí.

## 3. Leer

```python
capture = cv2.VideoCapture("videos/pan.mp4")
while True:
    ok, frame = capture.read()
    if not ok:
        break
```

- `VideoCapture` no lanza una excepción si el archivo no existe. Pregunta con `isOpened()`.
- `read()` devuelve dos valores: si pudo leer, y el fotograma, que es un array BGR como cualquier foto.
- `ok` es `False` al terminar el video y **también** si el archivo está dañado a la mitad. Por eso
  conviene contar los fotogramas leídos.

El total que declara el archivo, `CAP_PROP_FRAME_COUNT`, es una estimación. Con una cámara no existe.
No lo uses como límite del ciclo.

## 4. Escribir

```python
writer = cv2.VideoWriter("salida.mp4", fourcc, fps, (ancho, alto))
```

Tres trampas:

1. El tamaño va como `(ancho, alto)`, al revés de `frame.shape`.
2. Si un fotograma no mide exactamente ese tamaño, OpenCV **lo descarta**. Muestra la advertencia
   `Failed to write frame`, pero no lanza una excepción: tu programa sigue y el video sale vacío.
3. Sin `writer.release()` el archivo queda sin cerrar y no abre.

## 5. Una foto por vez

Un segundo de 1080p a 30 fps son 1920 × 1080 × 3 × 30 = 187 millones de bytes. Si guardas todos los
fotogramas en una lista, un video de un minuto agota la memoria. Lee uno, procésalo, escríbelo y
olvídalo.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Advertencia `Failed to write frame` y un archivo de menos de 1 KB | Tamaño de fotograma distinto | Usa `(frame.shape[1], frame.shape[0])` |
| No se puede reproducir | Falta `release()` | Llámalo siempre al final |
| Se ve acelerado o lento | Escribiste otros fps | Copia los fps del original |
| El proceso termina con `Killed` | Guardaste todos los fotogramas en memoria | Procesa uno por vez |

## ✅ Comprueba que lo entendiste

- [ ] Sé en qué segundo está el fotograma 90 a 30 fps
- [ ] Explico por qué dos `.mp4` pueden comportarse distinto
- [ ] Sé qué pasa si el fotograma no mide lo que declaraste

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Formatos de caja](02-formatos-de-caja.md) | [Tiempo real y presupuesto por fotograma](04-tiempo-real-y-presupuesto.md) |
