# La imagen como matriz

> El computador no ve una foto: ve una tabla de números. Casi todos los errores de principiante en
> visión vienen de leer esa tabla en el orden equivocado.

**Tiempo estimado**: 35 min

## 🎯 Objetivos

- Explicar qué es un píxel y qué es un canal
- Leer la forma `(alto, ancho, canales)` de una imagen
- Acceder a un píxel sin confundir filas y columnas
- Reconocer cuándo una imagen está en BGR y cuándo en RGB

## 1. Píxeles

Si amplías mucho una foto digital, ves cuadritos de un solo color. Cada cuadrito es un **píxel**
(*pixel*). Una foto de 810 píxeles de ancho por 1080 de alto tiene 810 × 1080 = 874 800 píxeles.

## 2. Canales

Cada píxel de color guarda **tres números**: cuánto azul, cuánto verde y cuánto rojo tiene. Cada uno
de esos tres colores es un **canal** (*channel*). Los números van de 0 (nada) a 255 (máximo).

| Azul | Verde | Rojo | Color que ves |
|:--:|:--:|:--:|---|
| 0 | 0 | 0 | Negro |
| 255 | 255 | 255 | Blanco |
| 0 | 0 | 255 | Rojo |
| 0 | 255 | 255 | Amarillo |

El máximo es 255 porque cada número ocupa 8 bits, y con 8 bits se escriben 256 valores: del 0 al 255.
En NumPy ese tipo se llama `uint8`, "entero sin signo de 8 bits".

## 3. La forma de la matriz

NumPy es la librería de Python para trabajar con tablas de números, llamadas **arrays**. OpenCV
(`cv2`) lee una foto y entrega un array de NumPy. Su **forma** (*shape*) tiene tres números:

```text
(1080, 810, 3)
  |     |   |
  |     |   canales
  |     ancho: número de columnas
  alto: número de filas
```

Primero va el **alto**. Es al revés de como solemos decir "una foto de 810 por 1080".

## 4. Filas, columnas, x, y

![Ejes de una imagen y los tres valores de un píxel](../0-assets/02-imagen-como-matriz.svg)

El origen está en la **esquina superior izquierda**:

- **x** crece hacia la derecha: es la columna.
- **y** crece hacia **abajo**: es la fila. En matemáticas suele crecer hacia arriba; aquí no.

Un array se lee `[fila, columna]`, que equivale a `[y, x]`:

```python
image[600, 400]   # fila 600, columna 400: y=600, x=400
```

En cambio, las funciones de dibujo de OpenCV piden los puntos como `(x, y)`. Esta tabla evita la
mayoría de los errores:

| Dónde | Orden |
|---|---|
| Leer o recortar un array: `image[...]` | `[y, x]` |
| `image.shape` | `(alto, ancho, canales)` |
| Puntos de `cv2.rectangle` | `(x, y)` |
| Tamaño en `cv2.resize` | `(ancho, alto)` |
| Cajas del modelo: `xyxy` | `x1, y1, x2, y2` |

## 5. Recortar

Un recorte pide un rango de filas y uno de columnas. El final del rango **no se incluye**:

```python
crop = image[405:861, 223:345]   # filas 405 a 860, columnas 223 a 344
```

El resultado mide 861 − 405 = 456 de alto y 345 − 223 = 122 de ancho.

**Impacto que sorprende**: un recorte no copia los números, apunta a los mismos. Si pintas sobre
`crop`, también cambias `image`. Cuando necesites una copia independiente, agrega `.copy()`.

## 6. BGR y RGB

OpenCV guarda los canales en orden **azul, verde, rojo (BGR)**. Casi todo lo demás (Pillow,
Matplotlib, los navegadores y los modelos) usa **rojo, verde, azul (RGB)**.

Si mezclas los dos órdenes, el programa **no falla**. Muestra a las personas con piel azulada, o le
entrega al modelo colores cambiados. La conversión es una línea:

```python
rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
```

## 7. Cuánta memoria ocupa

Una foto de 1080 × 810 × 3 son 2 624 400 números de un byte: unos 2,6 MB en memoria. En disco el JPG
pesa mucho menos porque está comprimido. Un segundo de video a 30 fotos por segundo, sin comprimir,
ocuparía cerca de 79 MB. Por eso un video se procesa foto por foto.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `IndexError: index ... is out of bounds` | Escribiste `[x, y]` | Usa `[y, x]` |
| `'NoneType' object has no attribute 'shape'` | La ruta está mal: `imread` devolvió `None` | Comprueba `None` justo después de leer |
| Colores azulados | Mezcla de BGR y RGB | Convierte una sola vez, en un punto conocido |
| Pintas un recorte y cambia la foto original | El recorte comparte memoria | Agrega `.copy()` |

## ✅ Comprueba que lo entendiste

- [ ] Sé qué significa cada número de `(720, 1280, 3)`
- [ ] Sé escribir el píxel de x=50, y=20
- [ ] Sé por qué una foto puede verse azulada sin que el programa falle

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Qué es la detección de objetos](01-que-es-la-deteccion-de-objetos.md) | [De imagen a tensor](03-de-imagen-a-tensor.md) |
