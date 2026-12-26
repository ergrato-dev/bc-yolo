# La convolución

> Una ventana pequeña que recorre la foto y hace siempre la misma cuenta. Es la operación que más se
> repite dentro de YOLO.

**Tiempo estimado**: 35 min

## 🎯 Objetivos

- Calcular a mano la salida de una convolución
- Predecir el tamaño de la salida con padding y stride
- Contar los parámetros de una capa convolucional

## 1. Qué problema resuelve

La red de la semana 03 tenía un peso para cada píxel. Eso trae dos problemas:

- **Se olvida de los vecinos.** Al aplanar, no sabe qué píxel estaba al lado de cuál.
- **Aprende por posición.** Si la taza se mueve, los píxeles caen en otros pesos y hay que aprender todo
  de nuevo.

La **convolución** usa pocos pesos y los aplica en toda la foto. Un borde es un borde, esté donde esté.

## 2. El cálculo

Los pesos forman una cuadrícula pequeña llamada **kernel** (o filtro). En cada posición se multiplica
cada peso por el píxel que tiene debajo y se suma todo.

![Un kernel de 3 x 3 sobre una imagen con un borde](../0-assets/01-convolucion.svg)

La imagen es oscura a la izquierda (0) y clara a la derecha (9). El kernel resta la columna izquierda de
la derecha:

```text
Primera posición, tres filas iguales de  0 0 9:
  3 x (-1 x 0 + 0 x 0 + 1 x 9) = 27     hay un borde

Última posición, tres filas iguales de  9 9 9:
  3 x (-1 x 9 + 0 x 9 + 1 x 9) = 0      zona lisa
```

El resultado es otra imagen, llamada **mapa de características** (*feature map*): vale mucho donde
aparece lo que el kernel busca. Aquí elegiste tú los pesos. En una red **se aprenden**, con el mismo ciclo
de la semana 03.

## 3. El tamaño de la salida

Un kernel de 3 × 3 cabe en 3 posiciones de una fila de 5 píxeles. Por eso 5 × 5 se reduce a 3 × 3. Dos
ajustes cambian ese tamaño:

- **Padding**: bordes de ceros que se agregan alrededor. Con 1 y un kernel de 3, el tamaño no cambia.
- **Stride**: cuántos píxeles avanza la ventana. Con 2, la salida mide cerca de la mitad.

```text
salida = (entrada + 2 x padding - kernel) / stride + 1       la división se redondea hacia abajo
```

| Entrada | Kernel | Padding | Stride | Salida |
|:--:|:--:|:--:|:--:|:--:|
| 5 | 3 | 0 | 1 | 3 |
| 32 | 3 | 1 | 1 | 32 |
| 640 | 3 | 1 | 2 | 320 |

La última fila es la primera capa de YOLO26 nano.

## 4. Varios canales y varios kernels

Una foto a color tiene 3 canales, así que cada kernel tiene 3 capas de pesos, una por canal, y suma todo
en **un** solo mapa. Una capa usa muchos kernels, cada uno con su mapa y su sesgo:

```text
parámetros = (kernel x kernel x canales de entrada + 1) x cantidad de kernels
           = (3 x 3 x 3 + 1) x 16 = 448
```

Esos 448 sirven para una foto de cualquier tamaño. La capa oculta de la semana 03 tenía 196 672 y solo
aceptaba 32 × 32.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `expected input... to have 3 channels, but got 32 channels instead` | La foto está en HWC | `permute(2, 0, 1)` |
| La salida mide menos de lo esperado | Falta padding | Con kernel 3, usa `padding=1` |

## ✅ Comprueba que lo entendiste

- [ ] Calculo la salida con entrada 28, kernel 5, padding 0 y stride 1 (respuesta: 24)
- [ ] Cuento los parámetros con 16 canales de entrada y 32 kernels de 3 × 3 (respuesta: 4640)
- [ ] Explico por qué una zona lisa da 0 con el kernel de bordes

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Semana 04 — CNN y detección por dentro](../README.md) | [La CNN y el campo receptivo](02-la-cnn-y-el-campo-receptivo.md) |
