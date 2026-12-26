# Formatos de caja

> La misma caja se puede escribir de cuatro formas. Leer una como si fuera otra no lanza ningún error:
> dibuja un rectángulo en el lugar equivocado.

**Tiempo estimado**: 35 min

## 🎯 Objetivos

- Reconocer los formatos de caja más usados
- Convertir de esquinas a formato YOLO y de vuelta
- Explicar para qué se normaliza una caja

## 1. Cuatro formas de escribir lo mismo

![Una caja escrita como esquinas, como esquina y tamaño, y como centro y tamaño](../0-assets/02-formatos-de-caja.svg)

Para la persona de la semana 01, en una foto de 810 × 1080:

| Formato | Contenido | Valores | Quién lo usa |
|---|---|---|---|
| **xyxy** | Dos esquinas | `223, 405, 345, 861` | `box.xyxy` y `cv2.rectangle` |
| **xywh de COCO** | Esquina superior izquierda, ancho y alto | `223, 405, 122, 456` | Archivos de COCO |
| **xywh de Ultralytics** | **Centro**, ancho y alto | `284, 633, 122, 456` | `box.xywh` |
| **YOLO** | Centro, ancho y alto, entre 0 y 1 | `0.3506, 0.5861, 0.1506, 0.4222` | Etiquetas de entrenamiento |

**Cuidado**: dos formatos se llaman `xywh` y no son iguales. En COCO, x e y son una esquina. En
Ultralytics son el centro. Antes de usar un dataset ajeno, dibuja sus cajas sobre algunas fotos.

## 2. De esquinas a YOLO

```text
centro x = (x1 + x2) / 2 / ancho de la foto = (223 + 345) / 2 / 810  = 0,3506
centro y = (y1 + y2) / 2 / alto de la foto  = (405 + 861) / 2 / 1080 = 0,5861
ancho    = (x2 - x1) / ancho de la foto     = 122 / 810              = 0,1506
alto     = (y2 - y1) / alto de la foto      = 456 / 1080             = 0,4222
```

Las x se dividen entre el **ancho** y las y entre el **alto**.

## 3. Para qué normalizar

Una caja **normalizada** se expresa como fracción de la foto. 0,3506 significa "al 35 % del ancho".
Sigue siendo válida si cambias el tamaño de la foto sin deformarla: a la mitad, la misma caja cae en el
lugar correcto sin tocar la etiqueta.

A cambio, no sirve sola: para dibujarla necesitas saber cuánto mide la foto.

## 4. Cajas que se salen

Un objeto cortado por el borde puede dar una caja con x negativa o mayor que el ancho. Hay que
**recortarla** (*clip*) a los límites de la foto:

```text
x1 = -12 pasa a 0
y2 = 1100 pasa a 1080, si la foto mide 1080 de alto
```

Si no lo haces, un recorte con índice negativo no falla. Python cuenta desde el final:
`image[0:100, -12:60]` devuelve un recorte vacío y el error aparece más tarde, en otra línea.

## 5. Enteros o decimales

Calcula siempre con decimales y redondea solo al final, para dibujar o guardar. Si redondeas en cada
paso, el error se acumula y la caja se corre varios píxeles.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Caja corrida la mitad de su tamaño | Leíste un centro como si fuera una esquina | Confirma cuál de los dos `xywh` es |
| Caja correcta en x y mala en y | Dividiste las dos entre el ancho | x con ancho, y con alto |
| Recorte vacío, `size.width>0` en un error de OpenCV | Coordenadas negativas | Recorta la caja primero |

## ✅ Comprueba que lo entendiste

- [ ] Convierto `(0, 0, 405, 540)` en una foto de 810 × 1080 (respuesta: `0.25, 0.25, 0.5, 0.5`)
- [ ] Explico la diferencia entre los dos `xywh`
- [ ] Sé por qué una caja normalizada sobrevive a un cambio de tamaño

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Redimensionar sin deformar](01-redimensionar-sin-deformar.md) | [Qué es un video](03-que-es-un-video.md) |
