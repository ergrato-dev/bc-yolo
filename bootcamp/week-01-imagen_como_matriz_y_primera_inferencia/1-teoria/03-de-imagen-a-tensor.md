# De imagen a tensor

> El modelo no acepta tu foto tal como sale de OpenCV. Antes pasa por cinco cambios. Ultralytics los
> hace por ti, pero cuando uses el modelo sin Ultralytics (semana 13) los escribirás tú.

**Tiempo estimado**: 30 min

## 🎯 Objetivos

- Explicar qué es un tensor
- Nombrar los cambios que recibe una foto antes de entrar al modelo
- Leer la forma `(1, 3, 640, 480)`

## 1. Qué es un tensor

Un **tensor** es una tabla de números con cualquier cantidad de dimensiones. Un array de NumPy
también lo es. La diferencia práctica está en la librería: los tensores de **PyTorch** pueden vivir en
una tarjeta gráfica y recuerdan las operaciones necesarias para entrenar.

| Dimensiones | Ejemplo | Forma |
|:--:|---|---|
| 0 | Una confianza | `()` |
| 1 | Una caja | `(4,)` |
| 2 | Una foto en grises | `(alto, ancho)` |
| 3 | Una foto a color | `(alto, ancho, 3)` |
| 4 | Un grupo de fotos | `(cantidad, 3, alto, ancho)` |

## 2. Los cinco cambios

![Los cinco cambios de una foto antes de entrar al modelo](../0-assets/03-de-imagen-a-tensor.svg)

| # | Cambio | Para qué | Si lo olvidas |
|:--:|---|---|---|
| 1 | **Reducir** el tamaño | Menos píxeles, menos cálculo. El lado largo queda en 640 | El modelo tarda mucho más |
| 2 | **BGR a RGB** | El modelo se entrenó con fotos RGB | No hay error, pero los colores van cambiados |
| 3 | **Normalizar**: dividir entre 255 | El modelo espera decimales entre 0 y 1 | Los resultados pierden sentido |
| 4 | **Mover los canales** al inicio | PyTorch espera `(canales, alto, ancho)` | Error de forma |
| 5 | **Agregar el lote** | El modelo procesa grupos, aunque sea de una foto | Error de forma o un tratamiento especial |

## 3. HWC y CHW

Verás dos siglas en la documentación. Vienen del inglés: *Height* (alto), *Width* (ancho) y
*Channels* (canales).

- **HWC**: alto, ancho, canales. Así entrega OpenCV: `(640, 480, 3)`.
- **CHW**: canales, alto, ancho. Así espera PyTorch: `(3, 640, 480)`.

Mover los canales **no cambia ningún valor**, solo el orden de lectura. En HWC lees "píxel por
píxel, sus tres colores". En CHW lees "toda la capa roja, luego toda la verde, luego toda la azul".

## 4. El lote

Un **lote** (*batch*) es un grupo de fotos que se procesa junto. Una tarjeta gráfica tarda casi lo
mismo con una foto que con varias, así que agruparlas aprovecha mejor el equipo. La forma final es:

```text
(1, 3, 640, 480)
 |  |   |    |
 |  |   |    ancho
 |  |   alto
 |  canales
 fotos en el lote
```

A esta forma se le llama **NCHW**, donde la N es el número de fotos.

## 5. Por qué 640

YOLO26 se entrenó con fotos cuyo lado largo medía 640 píxeles. Con otro tamaño también funciona, pero
hay un intercambio:

- **Más grande**: ve mejor los objetos pequeños y tarda más.
- **Más pequeño**: es más rápido y pierde objetos pequeños.

El alto y el ancho deben ser múltiplos de 32, porque el modelo reduce la imagen a la mitad cinco
veces, y 2 × 2 × 2 × 2 × 2 = 32. La foto de ejemplo mide 1080 × 810. Al llevar 1080 a 640, el ancho
queda en 480, que ya es múltiplo de 32. Si no lo fuera, Ultralytics agregaría un borde gris. Esa
técnica se llama *letterbox* y la programas en la semana 02.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `expected input ... to have 3 channels, but got 640 channels` | Los canales siguen al final | Pasa de HWC a CHW |
| Cero detecciones con un modelo propio | Olvidaste dividir entre 255 | Revisa el rango: debe ser de 0 a 1 |
| Objetos deformados | Redujiste sin conservar la proporción | Usa *letterbox* (semana 02) |

## ✅ Comprueba que lo entendiste

- [ ] Puedo nombrar los cinco cambios en orden
- [ ] Sé qué significa cada número de `(8, 3, 640, 640)`
- [ ] Sé qué cambio, si falta, no produce ningún error visible

---

| ← Anterior | Siguiente → |
|:---|---:|
| [La imagen como matriz](02-la-imagen-como-matriz.md) | [Qué devuelve el modelo](04-que-devuelve-el-modelo.md) |
