# Proyecto — Módulo boxes

> El detector propone decenas de cajas y tu código decide cuáles quedan. Hoy lo escribes, y demuestras que
> elige lo mismo que la librería que usa todo el mundo.

**Tiempo estimado**: 2 h 30 min

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Un módulo, `boxes.py`, que calcula IoU entre muchas cajas y elimina repetidas por clase, con pruebas propias y
comparado con torchvision en las fotos de tu dominio.

## 📦 Qué añade esta semana

| Archivo | Qué es | Quién lo usa después |
|---|---|---|
| `boxes.py` | IoU, matriz de IoU y NMS por clase | Semana 07: métricas. Semana 13: inferencia sin Ultralytics |
| `test_boxes.py` | Sus pruebas | Semana 15: integración continua |
| `nms_compare.py` y `output/nms.json` | Comparación con torchvision | Este informe |
| `boxes_report.md` | El umbral que le conviene a tu dominio | Semana 07: análisis de errores |

## ✅ Requisitos verificables

- Las pruebas de convolution.py pasan
- La CNN acierta al menos el 90 % con las figuras movidas 4 píxeles
- La CNN está comparada con la red de la semana 03 en tus recortes
- raw_output.py entrega cajas repetidas de photos/bus.jpg
- boxes.py, test_boxes.py y nms_compare.py no tienen TODO pendientes
- Las pruebas de boxes.py pasan
- iou_matrix coincide con torchvision
- nms coincide con torchvision en tres umbrales
- nms_by_class coincide con torchvision
- test_boxes.py detecta una IoU que no trata las cajas separadas
- test_boxes.py detecta un NMS que ignora la confianza, no borra o borra de más
- test_boxes.py detecta un NMS que mezcla clases
- nms_compare.py elige las mismas cajas que torchvision en todas tus fotos
- boxes_report.md no tiene ningún PENDIENTE

## 🚦 Paso a paso

### Paso 1: Copiar los archivos iniciales

Primero comprueba que guardaste la práctica 04, porque `boxes.py` y `test_boxes.py` se reemplazan:

```bash
cd ~/code/vision
git status --short boxes.py test_boxes.py
```

No debe imprimir nada. Los nuevos incluyen tu `iou` y sus pruebas:

```bash
cd ~/code/vision
STARTER=~/code/bc-yolo/bootcamp/week-04-cnn_y_deteccion_por_dentro/3-proyecto/starter
cp "$STARTER/boxes.py" "$STARTER/test_boxes.py" "$STARTER/nms_compare.py" "$STARTER/boxes_report.md" .
```

### Paso 2: Completar el código

En orden, borrando cada `raise NotImplementedError`:

| TODO | Función | Te ayuda |
|:--:|---|---|
| 1 | `iou_matrix` | Las líneas de `iou`, con `np.minimum` y `np.maximum` en lugar de `min` y `max`. Para la unión cero: `np.divide(x, y, out=np.zeros_like(y), where=y > 0)` |
| 2 | `nms` | Lo que hiciste en papel. `order[0]` es la mejor y `order[1:]`, el resto. `resto[condición]` filtra |
| 3 | `nms_by_class` | `np.unique(classes)` da las clases que hay. `nms` responde posiciones del grupo: `positions[i]` las traduce |
| 4 | Cuatro pruebas en `test_boxes.py` | Cajas de 10 × 10, como A |
| 5 | `clean` en `nms_compare.py` | Compara con `sorted`: importa qué cajas quedan, no su orden |

**¿Por qué `None` en el TODO 1?** `a[:, 2]` tiene forma `(N,)`. `a[:, None, 2]` tiene forma `(N, 1)`: una columna. Al
combinarla con una fila `(1, M)`, NumPy repite las dos y entrega `(N, M)`, todas las parejas de una vez. Eso se
llama **broadcasting**.

Con los TODO 1 a 4:

```bash
cd ~/code/vision
uv run python test_boxes.py
# boxes.py: todas las pruebas pasan
```

Con el TODO 5:

```bash
cd ~/code/vision
uv run python nms_compare.py
# bus.jpg: 48 cajas, quedan 5, igual que torchvision: True
```

Después aparece una línea por cada foto de `photos/domain`. Si alguna dice `0 cajas`, el modelo no reconoce esos
objetos: es normal si tus clases no están en COCO.

Abre las imágenes `output/nms_*.png`: en gris, las borradas; en azul, las que quedan.

### Paso 3: Mover el umbral

Ejecuta con tres umbrales y anota cuántas cajas quedan en cada foto:

```bash
cd ~/code/vision
for iou in 0 0.5 0.95; do echo "iou $iou"; uv run python nms_compare.py --iou $iou; done
```

En `bus.jpg` quedan 3, 5 y 9. Con 0 se pierden dos personas reales, porque sus cajas tocan otra. Con 0,95 sobran
cuatro repetidas. Busca en tus fotos dos objetos de la misma clase que se tapen. Si no tienes ninguna, toma
una y guárdala en `photos/domain`, sin personas ni datos personales.

### Paso 4: Escribir el informe

Completa `boxes_report.md`:

- **Umbrales**: `bus.jpg` y dos fotos tuyas, con las cajas que quedan en cada caso y los objetos que hay de verdad.
- **Un fallo de NMS**: una foto donde sobra o falta una caja. Explica cuál IoU lo provocó. Si no aparece ninguno,
  describe la foto que lo provocaría.
- **CNN contra red aplanada**: los datos de `output/cnn_crops.json` y cuántos recortes de validación
  representa la diferencia.

### Paso 5: Comprobar y guardar

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 04
# ...
# 14/14 comprobaciones superadas.
```

Tres comprobaciones ejecutan tus pruebas con funciones dañadas a propósito. Si una falla, tus pruebas aceptan
código incorrecto: revisa el inciso del TODO 4 que indica.

```bash
cd ~/code/vision
git add boxes.py test_boxes.py nms_compare.py boxes_report.md
git commit -m "feat: add NMS with tests"
git status --short
```

La última orden no imprime nada.

## 🎨 Criterios de calidad

- Las pruebas usan números que se comprueban en papel, y su comentario muestra la cuenta.
- `nms` usa `iou_matrix` y `nms_by_class` usa `nms`: ninguna fórmula se repite.
- El umbral elegido se justifica con fotos de tu dominio.

## 💡 Adaptación a tu dominio

| Si en tu dominio... | Entonces |
|---|---|
| Los objetos van apilados o en fila | Prueba umbrales más altos y revisa si aparecen repetidas |
| Los objetos están siempre separados | El umbral casi no cambia nada: demuéstralo con tus números |
| Un objeto suele estar encima de otro de distinta clase | Explica por qué el NMS por clase conserva los dos |

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `operands could not be broadcast together` | Falta `None` en una de las dos cajas | `a[:, None, 2]` y `b[None, :, 2]` |
| El programa no termina | `order` no se reduce en cada vuelta | Quita siempre la primera posición |
| `match` es `False` con clases mezcladas | Devolviste posiciones del grupo | Tradúcelas con `positions` |
| Error de índice con `[]` en `nms` | `order[0]` sin comprobar si quedan cajas | `while len(order):` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 04 — IoU a mano](../2-practicas/04-iou-a-mano.md) | [Rúbrica de evaluación — Semana 04](../rubrica-evaluacion.md) |
