# Práctica 04 — Detectar en video

> Vas a medir si tu equipo alcanza el tiempo real y qué ganas al saltar fotogramas.

**Tiempo estimado**: 1 h

## 🎯 Qué vas a conseguir

- El tiempo real de tu equipo por fotograma
- Una comparación entre detectar siempre y detectar cada N
- Un criterio para elegir N

## 📋 Antes de empezar

Termina la [práctica 03](03-leer-y-crear-video.md) y lee
[Tiempo real y presupuesto por fotograma](../1-teoria/04-tiempo-real-y-presupuesto.md). Cierra los
programas pesados y conecta el cargador: un portátil con batería puede ir más lento.

## Paso 1: Medir

Crea `detect_video.py`:

```python
import time

import cv2
from ultralytics import YOLO

model = YOLO("models/yolo26n.pt")
capture = cv2.VideoCapture("videos/pan.mp4")
if not capture.isOpened():
    raise SystemExit("No se pudo abrir videos/pan.mp4")

fps = capture.get(cv2.CAP_PROP_FPS)
times = []
counts = []
while True:
    ok, frame = capture.read()
    if not ok:
        break
    start = time.perf_counter()
    result = model.predict(frame, conf=0.25, verbose=False)[0]
    times.append((time.perf_counter() - start) * 1000)
    counts.append(len(result.boxes))
capture.release()

# El primer fotograma prepara el modelo y tarda más: no representa al resto.
times = sorted(times[1:])
median = times[len(times) // 2]
print(f"presupuesto por fotograma a {fps:.0f} fps: {1000 / fps:.1f} ms")
print(f"tiempo mediano: {median:.1f} ms -> {1000 / median:.0f} fps posibles")
print("detecciones, cada 10 fotogramas:", counts[::10])
```

`time.perf_counter()` es el reloj de Python para medir intervalos cortos. Al ordenar la lista y tomar
el valor del centro obtienes la mediana.

```bash
cd ~/code/vision
uv run python detect_video.py
# presupuesto por fotograma a 30 fps: 33.3 ms
# tiempo mediano: 32.5 ms -> 31 fps posibles
# detecciones, cada 10 fotogramas: [3, 3, 3, 3, 3, 4, 4, 4, 4]
```

Ese tiempo es de un AMD Ryzen 9 270 sin usar GPU. **El tuyo será distinto.** Ejecuta el programa tres
veces y anota las tres medianas.

**Verifica**: la tercera línea no depende de la velocidad y debería coincidir. Las detecciones pasan de
3 a 4 porque la cámara baja y otra persona entra en la imagen.

## Paso 2: Saltar fotogramas

Crea `skip_frames.py`:

```python
import time

import cv2
from ultralytics import YOLO

model = YOLO("models/yolo26n.pt")

for every in (1, 2, 3, 5):
    capture = cv2.VideoCapture("videos/pan.mp4")
    if not capture.isOpened():
        raise SystemExit("No se pudo abrir videos/pan.mp4")
    index = 0
    detected = 0
    start = time.perf_counter()
    while True:
        ok, frame = capture.read()
        if not ok:
            break
        if index % every == 0:
            model.predict(frame, conf=0.25, verbose=False)
            detected += 1
        index += 1
    capture.release()
    seconds = time.perf_counter() - start
    print(f"cada {every}: {detected} detecciones, {seconds:.1f} s de proceso para {index / 30:.1f} s de video")
```

`index % every == 0` es verdadero cuando `index` es múltiplo de `every`: el operador `%` da el resto de
la división.

```bash
cd ~/code/vision
uv run python skip_frames.py
# cada 1: 90 detecciones, 3.4 s de proceso para 3.0 s de video
# cada 2: 45 detecciones, 1.7 s de proceso para 3.0 s de video
# cada 3: 30 detecciones, 1.0 s de proceso para 3.0 s de video
# cada 5: 18 detecciones, 0.7 s de proceso para 3.0 s de video
```

**Interpreta**: en ese equipo, detectar siempre tarda más que el propio video, y con cada 2 ya sobra
tiempo. Compara los segundos de proceso con los 3,0 de video en **tu** salida.

## Paso 3: Decidir

Completa la tabla con tus números y elige:

| Pregunta | Tu respuesta |
|---|---|
| ¿Cuál es el menor N que procesa más rápido que el video? | |
| ¿Cuántos píxeles se mueve por fotograma el objeto más rápido de tu dominio? | |
| Con ese N, ¿cuál es el atraso máximo? Velocidad × (N − 1) | |
| ¿Es pequeño frente al tamaño del objeto? | |

**Por qué**: el tiempo te da el N mínimo y el movimiento te da el máximo. Si el mínimo supera al
máximo, tu equipo no alcanza y toca reducir la entrada o usar otro equipo.

## Paso 4: Guardar tu trabajo

```bash
cd ~/code/vision
git add detect_video.py skip_frames.py
git commit -m "feat: measure detection speed on video"
git status --short
```

## ✅ Resultado

- [ ] Tienes tres medianas de tu equipo
- [ ] Sabes con qué N procesas más rápido que el video
- [ ] Puedes justificar tu N con tiempo y movimiento

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| Cientos de ms por fotograma | Otros programas ocupan el procesador, o modo de ahorro | Ciérralos y conecta el cargador |
| Las medianas cambian mucho | El equipo se calienta o hay procesos en segundo plano | Espera un minuto y repite |
| `No se pudo abrir videos/pan.mp4` | Falta el video | Repite el paso 2 de la práctica 03 |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 03 — Leer y crear video](03-leer-y-crear-video.md) | [Proyecto — Visor de detecciones](../3-proyecto/README.md) |
