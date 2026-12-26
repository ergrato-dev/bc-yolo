# Qué es la detección de objetos

> Una foto de una mesa puede responder preguntas distintas: ¿hay una taza?, ¿dónde está?, ¿qué
> píxeles ocupa? Cada pregunta es una tarea diferente, y elegir mal la tarea sale caro.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Distinguir clasificación, detección y segmentación
- Leer una detección: clase, caja y confianza
- Explicar qué es un modelo preentrenado y qué límite tiene
- Decidir si un problema necesita detección

## 1. Qué problema resuelve

Imagina que administras una cafetería y quieres saber cuántas tazas quedan sin recoger en cada mesa.
Una cámara te da fotos, pero una foto no responde: alguien tiene que mirarla.

Un programa normal tampoco sirve. Tendrías que escribir reglas como "si hay un círculo blanco, es una
taza", y fallarían con una taza azul, vista de lado o medio tapada. La **visión por computador**
(*computer vision*) resuelve esto de otra forma: en lugar de escribir reglas, se le muestran miles de
ejemplos a un **modelo**, y el modelo ajusta sus propios números hasta reconocer el patrón.

## 2. Tres tareas que se confunden

![Clasificación, detección y segmentación sobre la misma escena](../0-assets/01-tres-tareas.svg)

| Tarea | Pregunta que responde | Qué entrega | Ejemplo |
|---|---|---|---|
| **Clasificación** (*classification*) | ¿Qué hay en la imagen? | Una etiqueta para toda la foto | "Esta foto es de una mesa" |
| **Detección** (*object detection*) | ¿Qué objetos hay y dónde? | Una caja por objeto | "Una taza aquí y un libro allá" |
| **Segmentación** (*segmentation*) | ¿Qué píxeles son de cada objeto? | Una silueta por objeto | "Estos píxeles exactos son la taza" |

Para contar tazas necesitas detección. La clasificación no cuenta, y la segmentación cuenta pero
cuesta más: etiquetar una silueta toma mucho más tiempo que dibujar una caja. Las demás tareas llegan
en la semana 11.

## 3. Las tres partes de una detección

Por cada objeto encontrado, el modelo entrega:

1. **Clase** (*class*): qué es. Por ejemplo, `cup`.
2. **Caja** (*bounding box*): el rectángulo que encierra el objeto, dado por dos esquinas.
3. **Confianza** (*confidence*): un número entre 0 y 1 que indica qué tan fuerte es la evidencia
   para el modelo.

La confianza **no es una probabilidad garantizada**. Un 0,88 no promete que el modelo acierte 88 de
cada 100 veces. Sirve para ordenar las detecciones y para descartar las débiles.

## 4. Qué es YOLO

YOLO significa *You Only Look Once*, "solo miras una vez". Antes de YOLO, muchos detectores trabajaban
en dos etapas: primero proponían zonas de la imagen y después clasificaban cada una. YOLO, presentado
en 2015, hace todo en una sola pasada. Por eso es rápido y se usa en video.

Hoy YOLO es una **familia** de modelos de distintos autores. En este bootcamp usas **YOLO26**, de la
empresa Ultralytics, en su tamaño más pequeño: `yolo26n`, donde la `n` es de *nano*. Tiene unos
2,6 millones de números ajustables y corre en un computador sin tarjeta gráfica.

## 5. Modelo preentrenado

**Entrenar** es ajustar los números del modelo con ejemplos. **Inferir** (*inference*) es usar el
modelo ya entrenado con una foto nueva. Esta semana solo infieres.

El archivo `yolo26n.pt` ya viene entrenado con **COCO**, un conjunto público de fotos con 80 clases
cotidianas: `person`, `bus`, `cup`, `book`, `cell phone` y otras.

La consecuencia es directa: **el modelo solo puede nombrar esas 80 clases**. Si le muestras un
extintor, no dirá "no sé". Callará, o lo confundirá con algo que sí conoce. Para enseñarle clases
nuevas hay que etiquetar datos (semana 05) y entrenar (semana 06).

## 6. Cuándo no usar detección

| Situación | Mejor opción |
|---|---|
| Leer un código de barras o QR | Un lector de códigos: es exacto y no se entrena |
| Saber si una luz está encendida, con cámara fija | Comparar el brillo de una zona de la foto |
| Decidir si una foto es de un gato o de un perro, sin ubicarlo | Clasificación |
| Medir el área exacta de una hoja | Segmentación |

## 🧯 Errores comunes

| Error | Por qué ocurre | Qué hacer |
|---|---|---|
| Creer que el modelo conoce cualquier objeto | Se ve reconocer buses y personas | Revisa la lista de clases antes de prometer algo |
| Leer la confianza como porcentaje de acierto | Va de 0 a 1, como una probabilidad | Mide aciertos con fotos etiquetadas (semana 07) |
| Elegir segmentación "porque es más precisa" | Parece mejor | Pregunta si alguien va a usar la silueta |

## ✅ Comprueba que lo entendiste

- [ ] Puedo decir qué tarea necesita "contar carros en un parqueadero"
- [ ] Sé nombrar las tres partes de una detección
- [ ] Sé por qué el modelo no reconoce un extintor

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Semana 01 — La imagen como matriz y tu primera inferencia](../README.md) | [La imagen como matriz](02-la-imagen-como-matriz.md) |
