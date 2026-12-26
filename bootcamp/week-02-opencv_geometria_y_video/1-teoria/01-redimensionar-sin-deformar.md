# Redimensionar sin deformar

> El modelo pide un tamaño fijo y tus fotos tienen cualquier otro. La forma de resolverlo decide si una
> taza sigue pareciendo una taza.

**Tiempo estimado**: 35 min

## 🎯 Objetivos

- Explicar por qué estirar una foto daña la detección
- Calcular a mano la escala y el margen de un *letterbox*
- Devolver una coordenada del modelo a la foto original

## 1. Qué problema resuelve

Tienes una foto de 1280 × 720 y el modelo trabaja con 640 × 640. Hay tres salidas:

| Opción | Qué pasa | Problema |
|---|---|---|
| **Estirar** | Cada lado se ajusta por separado | Las personas salen más delgadas y los círculos se vuelven óvalos |
| **Recortar** | Se queda el centro | Pierdes lo que había a los lados |
| **Letterbox** | Se reduce sin deformar y se rellena lo que sobra | Unos píxeles no aportan información |

La **proporción** (*aspect ratio*) es el ancho dividido entre el alto. En esa foto, 1280 / 720 = 1,78.
Estirarla a 640 × 640 la deja en 1. El modelo aprendió con objetos de proporciones normales, así que
los deformados le cuestan más.

*Letterbox* es el nombre en inglés de las franjas negras que ves al poner una película ancha en un
televisor.

## 2. El cálculo

![Letterbox de una foto horizontal y regreso a la foto original](../0-assets/01-letterbox.svg)

**Paso 1. La escala.** Calcula cuánto habría que reducir cada lado y toma el **menor** valor:

```text
640 / 1280 = 0,5      para que quepa el ancho
640 / 720  = 0,889    para que quepa el alto
escala = 0,5
```

Con el mayor, 0,889, el ancho quedaría en 1138 y no cabría.

**Paso 2. El tamaño nuevo.** 1280 × 0,5 = 640 y 720 × 0,5 = 360.

**Paso 3. El margen.** Sobran 640 − 360 = 280 píxeles de alto. Se reparten: 140 arriba y 140 abajo.

El relleno es gris, con valor 114 en los tres canales, porque así se entrenaron los modelos de esta
familia.

## 3. El camino de regreso

El modelo da sus cajas en coordenadas del *letterbox*. Para llevarlas a tu foto, **deshaz los pasos en
orden inverso**: primero quita el margen y después divide entre la escala.

```text
x original = (x - margen izquierdo) / escala
y original = (y - margen superior)  / escala
```

Ejemplo: el punto (371, 160) del *letterbox* pasa a ((371 − 0) / 0,5, (160 − 140) / 0,5) = (742, 40).

Por eso una función de *letterbox* devuelve tres cosas: la imagen, la escala y el margen. Si pierdes
la escala o el margen, las cajas quedan en el lugar equivocado y no hay forma de corregirlas.

## 4. Lo que hace Ultralytics

En la semana 01 viste entrar una foto con forma `(1, 3, 640, 480)`, que no es cuadrada. Ultralytics
rellena solo hasta el siguiente múltiplo de 32, para no gastar cálculo en gris. Tú completas el
cuadrado porque es más fácil de entender y porque es lo que pide un modelo exportado con tamaño fijo
(semana 13).

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Cajas corridas hacia abajo o a la derecha | No restaste el margen | Quita el margen antes de dividir |
| Cajas en posición correcta, pero de otro tamaño | Dividiste antes de restar | Respeta el orden inverso |
| `could not broadcast input array` | Usaste la escala mayor y la foto no cabe | Usa `min` |

## ✅ Comprueba que lo entendiste

- [ ] Calculo la escala y el margen de una foto de 810 × 1080 (respuesta: 0,593 y 80 a cada lado)
- [ ] Sé por qué se toma la escala menor
- [ ] Sé en qué orden se deshacen los pasos

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Semana 02 — OpenCV, geometría y video](../README.md) | [Formatos de caja](02-formatos-de-caja.md) |
