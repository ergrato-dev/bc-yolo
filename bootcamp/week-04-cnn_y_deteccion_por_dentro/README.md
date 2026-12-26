# Semana 04 — CNN y detección por dentro

> La semana pasada tu red veía una lista de números. Esta semana ve una imagen, y abres el detector para
> entender cómo llega de 8400 propuestas a cinco cajas.

## 🎯 Objetivos de la Semana

Al terminar eres capaz de:

- Calcular a mano una convolución y el tamaño de su salida
- Explicar por qué una CNN necesita menos parámetros que una red que aplana la foto
- Calcular el campo receptivo de una red pequeña
- Leer la salida de YOLO antes de limpiarla
- Programar IoU y NMS, y comprobarlos con pruebas propias
- Elegir un umbral de IoU y explicar qué se pierde al moverlo

## 📋 Prerrequisitos

- La [Semana 03](../week-03-redes_neuronales_con_pytorch/README.md) terminada: `check_week.py 03` en 11/11
- Los recortes de `photos/crops` y las fotos de `photos/domain`

## 📝 Contenidos

### Teoría

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [La convolución](1-teoria/01-la-convolucion.md) | 35 min |
| 02 | [La CNN y el campo receptivo](1-teoria/02-la-cnn-y-el-campo-receptivo.md) | 35 min |
| 03 | [De clasificar a detectar](1-teoria/03-de-clasificar-a-detectar.md) | 30 min |
| 04 | [IoU y NMS](1-teoria/04-iou-y-nms.md) | 40 min |

### Prácticas

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Una convolución a mano](2-practicas/01-una-convolucion-a-mano.md) | 1 h |
| 02 | [Una CNN](2-practicas/02-una-cnn.md) | 1 h 15 min |
| 03 | [La salida del detector](2-practicas/03-la-salida-del-detector.md) | 1 h |
| 04 | [IoU a mano](2-practicas/04-iou-a-mano.md) | 45 min |

### Proyecto

[Módulo boxes](3-proyecto/README.md): tu propio NMS, probado contra el de torchvision.

## ⏱️ Distribución del Tiempo (10 horas)

| Actividad | Horas |
|---|:--:|
| Teoría | 2,3 |
| Prácticas | 4 |
| Proyecto | 2,5 |
| Repaso de errores | 0,7 |
| Autoevaluación con la rúbrica | 0,5 |
| **Total** | **10** |

## 🎩 Trucos y atajos

- **Papel primero**: dibuja las dos cajas en una hoja cuadriculada y cuenta cuadros. Si tu función no da
  lo mismo, el error está en la función.
- **Mira las formas**: cuando dos arreglos no se combinan, imprime `a.shape` y `b.shape` antes de cambiar nada.
- **Prueba lo que rompe**: listas vacías, cajas sin área y cajas que solo se tocan.

## 📌 Entregables

- `convolution.py` y `test_convolution.py`, con las pruebas en verde
- `cnn.py` y la comparación con tu red de la semana 03
- `boxes.py`, `test_boxes.py` y `nms_compare.py` completos
- `boxes_report.md` sin pendientes
- La [rúbrica](rubrica-evaluacion.md) respondida antes de mirar las respuestas

## ✅ Verificación

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 04
# 14/14 comprobaciones superadas.
```

## 🔗 Navegación

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Glosario — Semana 03](../week-03-redes_neuronales_con_pytorch/5-glosario/README.md) | [La convolución](1-teoria/01-la-convolucion.md) |
