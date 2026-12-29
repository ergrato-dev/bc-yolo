# Objetos pequeños

> Un objeto que en tu foto mide 200 píxeles puede llegarle a la red con 16. No es que no lo reconozca: casi no lo recibe.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Calcular cuántos píxeles de un objeto recibe la red
- Explicar la detección por recortes y su costo
- Elegir el solape entre recortes

## 1. El tamaño que cuenta

La foto se reduce hasta que su lado mayor mide lo mismo que la entrada, `imgsz`. El objeto se reduce con ella:

```text
píxeles que ve la red = píxeles en la foto × imgsz / lado mayor de la foto
```

Una cinta de 150 píxeles en una foto de 3200, con entrada de 640, llega con 30. Con entrada de 320, con 15.

En la semana 08 viste que la salida más fina de YOLO usa casillas de 8 píxeles. Un objeto de 15 ocupa unas dos casillas por lado. Con tan poco,
una taza y una caja blanca son iguales.

El conjunto COCO llama **pequeño** a un objeto con menos de 32 × 32 píxeles de área. Es una convención útil: si muchas de tus cajas
quedan por debajo, **medidas a la entrada de la red**, tienes este problema.

## 2. Tres salidas

| Opción | Cuándo | Costo |
|---|---|---|
| Acercar la cámara | Siempre que puedas | Ninguno para el modelo |
| Subir `imgsz` | Los objetos quedan cerca del límite | El doble de entrada son cuatro veces más píxeles |
| Detectar por recortes | Foto muy grande con objetos diminutos | Una inferencia por recorte |

Agrandar la foto con un editor no sirve: inventa píxeles, no detalle.

## 3. Detectar por recortes

![La foto completa se encoge; los recortes conservan el tamaño](../0-assets/01-recortes.svg)

La idea, conocida como **SAHI** (*Slicing Aided Hyper Inference*), tiene cuatro pasos:

1. Partir la foto en recortes que se solapan. También los verás llamados *tiles* o mosaicos.
2. Detectar en cada recorte. Como es más pequeño que la foto, se reduce menos.
3. Mover cada caja a su lugar en la foto: sumarle la esquina del recorte.
4. Eliminar las repetidas con NMS, el de la semana 04.

**No lo confundas con el aumento `mosaic`** de la semana 09. Aquel une cuatro fotos para entrenar. Este parte una para detectar.

## 4. El solape

Si dos recortes no comparten nada, un objeto en la frontera queda partido y ninguno lo ve entero. Con **solape**, los
vecinos comparten una franja.

La regla: **el solape debe ser mayor que tu objeto más grande**. Así, cualquier objeto cabe entero en algún recorte. Y entonces puedes
descartar sin miedo toda caja que toque un borde interior: es un pedazo, y el objeto completo está en el recorte vecino.

En la práctica 02 lo mides. Dos fotos con 37 objetos lejanos, entrada de 320 y recortes de 1000 píxeles:

| Método | Aciertos | Omitidos | Tiempo por foto |
|---|:--:|:--:|:--:|
| Foto completa | 8 | 29 | 44 ms |
| Recortes con solape de 300 | 37 | 0 | 262 ms |
| Recortes sin solape | 32 | 5 | 196 ms |

El mismo modelo, sin entrenar nada. El precio es el tiempo: seis veces más.

## 5. Cuándo no usarlo

En las fotos normales de val, donde los objetos son grandes, los mismos recortes **empeoran**: de 37 aciertos bajan a 33. Hay objetos que no
caben enteros en ningún recorte.

En video, seis veces más tiempo suele ser demasiado. Mide antes de decidir.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "Mi objeto mide 200 píxeles, es grande" | Falta reducirlo a la entrada de la red |
| "Uso recortes siempre, por si acaso" | Parten los objetos grandes y multiplican el tiempo |
| "Con NMS ya no necesito cuidar los bordes" | Un pedazo y el objeto entero se solapan poco: NMS deja los dos |

## ✅ Comprueba que lo entendiste

- [ ] Calculo con cuántos píxeles llega un objeto de 100 en una foto de 4000 con entrada de 640 (respuesta: 16)
- [ ] Explico por qué se descarta una caja que toca un borde interior
- [ ] Digo cuál es el solape mínimo para mi dominio

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Qué le falta al dataset](01-que-le-falta-al-dataset.md) | [Vocabulario abierto](03-vocabulario-abierto.md) |
