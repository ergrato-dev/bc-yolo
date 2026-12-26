# De clasificar a detectar

> Clasificar da una respuesta por foto. Detectar da una por cada lugar de la foto, y después hay que
> ordenar el desastre.

**Tiempo estimado**: 30 min

## 🎯 Objetivos

- Explicar de dónde salen las 8400 propuestas de YOLO
- Leer una columna de su salida
- Decir por qué un objeto recibe varias cajas

## 1. Una respuesta por casilla

La CNN de la teoría 02 reduce cada mapa a un número y pierde la posición. Un detector no hace ese paso:
conserva el mapa como una **cuadrícula** y pide a cada casilla su propia respuesta: qué hay aquí y qué caja
lo encierra.

## 2. Tres escalas

![Tres cuadrículas de 80, 40 y 20 casillas por lado](../0-assets/03-casillas.svg)

El **stride de la red** es cuántos píxeles de la foto cubre cada casilla. YOLO26 usa tres, con una entrada
de 640 × 640:

| Stride | Cuadrícula | Casillas | Le va mejor a |
|:--:|:--:|:--:|---|
| 8 | 80 × 80 | 6400 | Objetos pequeños |
| 16 | 40 × 40 | 1600 | Objetos medianos |
| 32 | 20 × 20 | 400 | Objetos grandes |
| | | **8400** | |

## 3. Qué dice cada casilla

La salida tiene forma `(84, 8400)`. Cada columna es una casilla y sus 84 números son:

- **4 de la caja**: centro `x`, centro `y`, ancho y alto, en píxeles de la imagen de 640.
- **80 de las clases**: una confianza entre 0 y 1 por cada clase de COCO.

La clase de la casilla es la de mayor confianza. Con tus propias clases, en la semana 06, el 80 cambia por
la cantidad que tengas.

## 4. De 8400 a unas pocas

1. **Umbral de confianza**: se descartan las casillas con poca seguridad. Es el `--conf` de `detect.py`.
2. **Repetidas**: varias casillas vecinas ven el mismo objeto y cada una propone su caja. Se conserva la
   mejor con **NMS**, que estudias en la teoría 04.
3. **Volver a la foto**: se deshace el letterbox con `scale` y `margin`, como en la semana 02.

## 5. ¿Y los modelos sin NMS?

YOLO26 trae dos **cabezas** (*heads*), las capas finales que producen las cajas:

| Cabeza | Cómo se entrena | ¿Necesita NMS? |
|---|---|:--:|
| Uno a muchos, la que se usa por defecto | Varias casillas responden por cada objeto | Sí |
| Uno a uno, con `nms=False` | Una sola casilla responde por cada objeto | No |

Según su documentación, la primera es un poco más precisa y la segunda ahorra ese paso. Aprendes NMS
porque es lo que ocurre por defecto, porque muchos otros detectores lo necesitan y porque explica fallos
que verás en tu dominio.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Las cajas salen corridas hacia abajo y a la derecha | Leíste el centro como si fuera la esquina | Resta la mitad del ancho y del alto |
| Las cajas no coinciden con el objeto | Falta deshacer el letterbox | Resta el margen y divide entre la escala |

## ✅ Comprueba que lo entendiste

- [ ] Calculo las casillas con una entrada de 320 × 320 (respuesta: 1600 + 400 + 100 = 2100)
- [ ] Digo la forma de la salida con 3 clases y entrada de 640 (respuesta: 7 × 8400)
- [ ] Explico por qué un objeto recibe varias cajas

---

| ← Anterior | Siguiente → |
|:---|---:|
| [La CNN y el campo receptivo](02-la-cnn-y-el-campo-receptivo.md) | [IoU y NMS](04-iou-y-nms.md) |
