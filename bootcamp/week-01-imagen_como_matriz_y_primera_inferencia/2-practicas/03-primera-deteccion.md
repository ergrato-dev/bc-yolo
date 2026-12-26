# Práctica 03 — Primera detección

> Con pocas líneas vas a encontrar un bus y cuatro personas. Lo importante es entender cada número que
> sale.

**Tiempo estimado**: 1 h

## 🎯 Qué vas a conseguir

- Descargar y verificar un modelo
- Detectar objetos y leer clase, confianza y caja
- Guardar una foto anotada

## 📋 Antes de empezar

Termina la [práctica 02](02-la-imagen-por-dentro.md) y lee
[Qué devuelve el modelo](../1-teoria/04-que-devuelve-el-modelo.md).

## Paso 1: Descargar el modelo

**Por qué**: Ultralytics lo descargaría solo al usarlo. Lo haces a mano para verificarlo **antes** de
abrirlo, porque un `.pt` puede ejecutar código.

```bash
cd ~/code/vision
curl -fL https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26n.pt -o models/yolo26n.pt
```

`-f` hace que `curl` falle si el servidor responde con un error, en lugar de guardar la página de
error como si fuera el modelo. `-L` sigue las redirecciones de GitHub.

**Verifica**:

```bash
cd ~/code/vision
ls -lh models/yolo26n.pt
# -rw-r--r-- 1 tu-usuario tu-usuario 5.3M ... models/yolo26n.pt
```

## Paso 2: Comprobar la huella

```bash
cd ~/code/vision
echo "9b09cc8bf347f0fc8a5f7657480587f25db09b34bf33b0652110fb03a8ad4fef  models/yolo26n.pt" | sha256sum --check
# models/yolo26n.pt: OK
```

Si dice `FAILED`, **no lo uses**: bórralo con `rm models/yolo26n.pt` y repite el paso 1.

## Paso 3: Detectar

Crea `first_detection.py`:

```python
import cv2
from ultralytics import YOLO

model = YOLO("models/yolo26n.pt")

# predict devuelve una lista con un resultado por imagen. Aquí hay una sola.
result = model.predict("photos/bus.jpg", conf=0.25, verbose=False)[0]

print("objetos detectados:", len(result.boxes))
for box in result.boxes:
    class_id = int(box.cls)
    class_name = result.names[class_id]
    confidence = float(box.conf)
    x1, y1, x2, y2 = [round(value) for value in box.xyxy[0].tolist()]
    print(f"{class_name:<8} confianza={confidence:.2f} caja=({x1}, {y1}, {x2}, {y2})")

cv2.imwrite("output/bus_detected.jpg", result.plot())
```

| Línea | Qué hace |
|---|---|
| `YOLO("models/yolo26n.pt")` | Carga el modelo en memoria |
| `conf=0.25` | Umbral: ignora lo que tenga menos de 0,25 |
| `verbose=False` | Evita el resumen que Ultralytics imprime por foto |
| `[0]` | Toma el primer resultado de la lista |
| `result.names[class_id]` | Traduce el número de clase a su nombre |
| `result.plot()` | Devuelve una copia de la foto con las cajas |

```bash
cd ~/code/vision
uv run python first_detection.py
# objetos detectados: 5
# bus      confianza=0.88 caja=(0, 230, 803, 751)
# person   confianza=0.87 caja=(49, 398, 240, 902)
# person   confianza=0.86 caja=(223, 405, 345, 861)
# person   confianza=0.85 caja=(670, 394, 810, 879)
# person   confianza=0.66 caja=(0, 553, 60, 871)
```

La última cifra puede variar un poco entre procesadores. Las clases y la cantidad deben coincidir.

Para abrir la carpeta de resultados y ver las imágenes, usa el comando de tu sistema:

```bash
cd ~/code/vision
explorer.exe output   # Windows con WSL2
xdg-open output       # Linux con escritorio
```

**Verifica**: `bus_detected.jpg` muestra cinco cajas con su nombre y su confianza.

## Paso 4: Interpretar una caja

La tercera línea dice `(223, 405, 345, 861)`. Son las mismas coordenadas que recortaste a mano en la
práctica 02. Léelas así:

- Esquina superior izquierda: x=223, y=405.
- Esquina inferior derecha: x=345, y=861.
- Ancho: 345 − 223 = 122. Alto: 861 − 405 = 456.

**Pregunta**: ¿por qué la persona de confianza 0,66 tiene `x1 = 0`?

<details>
<summary>Ver respuesta</summary>

Porque toca el borde izquierdo de la foto. Se ve cortada, el modelo tiene menos evidencia y por eso su
confianza es la más baja de las cinco.

</details>

## Paso 5: Ver las clases que conoce

```bash
cd ~/code/vision
uv run python -c "from ultralytics import YOLO; names = YOLO('models/yolo26n.pt').names; print(len(names)); print(sorted(names.values()))"
```

La primera línea dice `80`. Busca en la lista los objetos del dominio que te asignó tu instructor y
anota cuáles están. Lo usas en el proyecto.

## Paso 6: Guardar tu trabajo

```bash
cd ~/code/vision
git add first_detection.py
git commit -m "feat: run first detection"
git status --short
```

## ✅ Resultado

- [ ] `sha256sum` respondió `OK`
- [ ] Obtuviste 5 detecciones: 1 `bus` y 4 `person`
- [ ] Sabes calcular ancho y alto a partir de una caja

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `curl: (22) The requested URL returned error: 404` | La dirección quedó incompleta al copiar | Copia la línea completa |
| `FAILED` en la huella | Descarga cortada o archivo distinto | Borra el archivo y repite el paso 1 |
| `IndexError` al leer `box.xyxy` | Falta el `[0]` | Usa `box.xyxy[0]` |
| Ves un aviso `Creating new Ultralytics Settings` | Es la primera ejecución con esa configuración | Repite el paso 6 de la práctica 01 |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 02 — La imagen por dentro](02-la-imagen-por-dentro.md) | [Práctica 04 — Umbral y casos difíciles](04-umbral-y-casos-dificiles.md) |
