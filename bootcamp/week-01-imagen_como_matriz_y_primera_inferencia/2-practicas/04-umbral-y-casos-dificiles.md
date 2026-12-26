# Práctica 04 — Umbral y casos difíciles

> Un modelo que acierta en la foto de ejemplo no demuestra nada. Aquí buscas dónde se rompe.

**Tiempo estimado**: 1 h

## 🎯 Qué vas a conseguir

- Medir cómo cambia el resultado con el umbral
- Comprobar, sin suponer, qué dificulta la detección
- Contar aciertos, omitidos y falsos a mano

## 📋 Antes de empezar

Termina la [práctica 03](03-primera-deteccion.md).

## Paso 1: Recorrer umbrales

Crea `thresholds.py`:

```python
from ultralytics import YOLO

model = YOLO("models/yolo26n.pt")

for threshold in (0.05, 0.10, 0.25, 0.50, 0.75, 0.90):
    result = model.predict("photos/bus.jpg", conf=threshold, verbose=False)[0]
    names = [result.names[int(class_id)] for class_id in result.boxes.cls]
    print(f"{threshold:.2f} -> {len(names)} {names}")
```

```bash
cd ~/code/vision
uv run python thresholds.py
# 0.05 -> 9 ['bus', 'person', 'person', 'person', 'person', 'stop sign', 'handbag', 'skateboard', 'handbag']
# 0.10 -> 6 ['bus', 'person', 'person', 'person', 'person', 'stop sign']
# 0.25 -> 5 ['bus', 'person', 'person', 'person', 'person']
# 0.50 -> 5 ['bus', 'person', 'person', 'person', 'person']
# 0.75 -> 4 ['bus', 'person', 'person', 'person']
# 0.90 -> 0 []
```

**Interpreta**: entre 0,25 y 0,50 no cambia nada. Una zona estable como esa es buena señal: un cambio
pequeño del umbral no altera el resultado.

## Paso 2: Escribir tu predicción

Vas a modificar la foto de cuatro formas. **Antes de ejecutar**, copia esta tabla en un papel o en un
archivo y escribe cuántos objetos crees que encontrará en cada caso:

| Caso | Mi predicción | Resultado |
|---|:--:|:--:|
| Muy oscura (8 % del brillo) | | |
| Girada 180 grados | | |
| Reducida a la décima parte | | |
| Muy borrosa | | |

Predecir primero muestra qué ideas tuyas estaban equivocadas.

## Paso 3: Medir

Crea `hard_cases.py`:

```python
import cv2
import numpy as np
from ultralytics import YOLO

model = YOLO("models/yolo26n.pt")
image = cv2.imread("photos/bus.jpg")
if image is None:
    raise SystemExit("No se pudo leer photos/bus.jpg")

cases = {
    "original": image,
    "oscura": (image * 0.08).astype(np.uint8),
    "girada": cv2.rotate(image, cv2.ROTATE_180),
    "diminuta": cv2.resize(image, None, fx=0.1, fy=0.1),
    "borrosa": cv2.GaussianBlur(image, (61, 61), 0),
}

for name, case in cases.items():
    result = model.predict(case, conf=0.25, verbose=False)[0]
    found = [f"{result.names[int(box.cls)]} {float(box.conf):.2f}" for box in result.boxes]
    print(f"{name:<9} {len(found)} {found}")
    cv2.imwrite(f"output/case_{name}.jpg", result.plot())
```

- `(image * 0.08).astype(np.uint8)`: multiplicar produce decimales, y `astype` los devuelve a enteros
  de 0 a 255.
- `GaussianBlur(image, (61, 61), 0)`: mezcla cada píxel con sus vecinos en una ventana de 61 × 61. El
  tamaño debe ser impar para que haya un centro.

```bash
cd ~/code/vision
uv run python hard_cases.py
# original  5 ['bus 0.88', 'person 0.87', 'person 0.86', 'person 0.85', 'person 0.66']
# oscura    5 ['person 0.87', 'person 0.85', 'person 0.84', 'bus 0.83', 'person 0.59']
# girada    5 ['person 0.83', 'person 0.83', 'bus 0.82', 'person 0.82', 'person 0.51']
# diminuta  2 ['bus 0.66', 'person 0.46']
# borrosa   5 ['person 0.84', 'person 0.71', 'person 0.69', 'bus 0.54', 'person 0.44']
```

Para abrir la carpeta de resultados y ver las imágenes, usa el comando de tu sistema:

```bash
cd ~/code/vision
explorer.exe output   # Windows con WSL2
xdg-open output       # Linux con escritorio
```

## Paso 4: Sacar conclusiones con cuidado

- **El tamaño fue lo que más daño hizo.** La foto diminuta mide 81 × 108 píxeles: agrandarla no
  recupera los detalles perdidos. Se omitieron tres personas.
- **La oscuridad casi no afectó**, aunque parecía el caso más difícil. Ojo: oscurecer con una
  multiplicación no es una foto nocturna. Una foto nocturna real tiene además ruido y movimiento.
- **El desenfoque bajó la confianza** del bus de 0,88 a 0,54. Con un umbral de 0,60 se habría perdido.

Es **una sola foto**: sirve para plantear hipótesis, no para afirmar cómo se comporta el modelo en
general.

## Paso 5: Contar a mano

Abre `photos/zidane.jpg` y cuenta tú, sin el modelo, cuántas personas y corbatas (`tie`) se ven.
Después ejecuta:

```bash
cd ~/code/vision
uv run python -c "
from ultralytics import YOLO
model = YOLO('models/yolo26n.pt')
for conf in (0.05, 0.25):
    result = model.predict('photos/zidane.jpg', conf=conf, verbose=False)[0]
    print(conf, [result.names[int(c)] for c in result.boxes.cls])
"
# 0.05 ['person', 'person', 'tie', 'tie', 'cell phone', 'tie', 'tie']
# 0.25 ['person', 'person', 'tie']
```

Completa la tabla con tu conteo:

| Umbral | Objetos reales | Aciertos | Omitidos | Falsos |
|:--:|:--:|:--:|:--:|:--:|
| 0,05 | | | | |
| 0,25 | | | | |

**Verifica**: en cada fila, aciertos + omitidos = objetos reales, y aciertos + falsos = detecciones (7
y 3). Si no cuadra, contaste un objeto dos veces.

## Paso 6: Guardar tu trabajo

```bash
cd ~/code/vision
git add thresholds.py hard_cases.py
git commit -m "feat: measure thresholds and hard cases"
git status --short
```

## ✅ Resultado

- [ ] Comparaste tu predicción con el resultado
- [ ] Sabes qué caso hizo más daño y por qué
- [ ] Tu tabla de conteo cuadra

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `ksize.width % 2 == 1` en un error de OpenCV | La ventana de desenfoque es par | Usa números impares |
| La foto oscura sale con colores extraños | Falta `astype(np.uint8)` | Agrégalo |
| Tus confianzas difieren en 0,01 | Otro procesador redondea distinto | Es normal |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 03 — Primera detección](03-primera-deteccion.md) | [Proyecto — Detector base de tu dominio](../3-proyecto/README.md) |
