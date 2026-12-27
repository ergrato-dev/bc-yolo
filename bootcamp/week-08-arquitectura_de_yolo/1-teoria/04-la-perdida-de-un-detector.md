# La pérdida de un detector

> En la semana 06 viste bajar `box_loss` y `cls_loss`. Ahora las calculas.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Calcular a mano la pérdida de clase y la de caja de una casilla
- Explicar por qué el fondo puede dominar el entrenamiento
- Relacionar cada número de Ultralytics con su cuenta

## 1. Pérdida de clase

Cada casilla responde una pregunta de sí o no **por cada clase**: ¿hay taza?, ¿hay cuaderno? La función **sigmoide** convierte
su puntaje en una confianza `p` entre 0 y 1. La pérdida es la **entropía cruzada binaria** (*binary cross-entropy*, BCE):

| Lo correcto | Pérdida | Con `p = 0,9` | Con `p = 0,01` |
|---|---|:--:|:--:|
| Sí | −ln(p) | 0,105 | 4,605 |
| No | −ln(1 − p) | 2,303 | 0,010 |

Equivocarse con seguridad cuesta mucho. Acertar con seguridad, casi nada.

## 2. El peso del fondo

El mini-detector de la práctica 03 tiene 256 casillas y 3 clases: 768 preguntas por imagen, y casi todas se responden "no". Si
la red empieza dudando de todo, con `p = 0,5`:

```text
768 x 0,693 = 532
```

El fondo ahoga a los objetos. El truco es empezar con `p = 0,01` en todas las casillas:

```text
768 x 0,010 = 7,7
```

Se consigue con el sesgo inicial de la última capa: −4,6, porque la sigmoide de −4,6 es 0,01. YOLO hace algo parecido.

## 3. Pérdida de caja

Solo cuentan las casillas positivas. Mide lo que falta para superponerse del todo:

```text
pérdida = 1 - IoU
```

Una caja que cubre la mitad exacta del objeto tiene IoU 0,5 y pérdida 0,5.

¿Por qué no restar coordenadas y ya? Porque un error de 5 píxeles es grave en un objeto de 20 y nada en uno de 400. El IoU ya
tiene en cuenta el tamaño.

Tiene un límite: si las cajas no se tocan, el IoU es 0 y no dice hacia dónde moverse. YOLO usa **CIoU**, que además resta puntos
por la distancia entre los centros y por la diferencia de proporción. En el mini-detector no hace falta: las dos cajas contienen
el centro de la casilla, así que siempre se tocan.

## 4. Las tres de Ultralytics

![Qué casillas corrige cada pérdida](../0-assets/03-perdidas.svg)

| Nombre | Qué calcula | Casillas | Peso |
|---|---|---|:--:|
| `cls_loss` | BCE por clase | Todas | 0,5 |
| `box_loss` | 1 − CIoU | Positivas | 7,5 |
| `l1_loss` | Diferencia entre las distancias a los bordes | Positivas | 1,5 |

La total es la suma, cada una por su peso. Los valores que ves en pantalla **ya incluyen el peso**: `box_loss` de 0,75 equivale
a un error medio de 0,1.

Una diferencia más: en YOLO, lo correcto para una casilla positiva no siempre es 1. Es un número menor si su caja todavía no
ajusta. Por eso la confianza de una detección también refleja la calidad de su caja.

## 5. Leer las curvas con esto

| Qué ves | Qué significa |
|---|---|
| `cls_loss` alta y `box_loss` baja | Ajusta las cajas y confunde las clases. Revisa etiquetas o clases parecidas |
| `cls_loss` baja y `box_loss` alta | Reconoce, pero no ajusta. Revisa la regla de bordes de tu guía de etiquetado |
| Ninguna baja | Tasa equivocada, o etiquetas corridas |

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "`box_loss` de 0,9 es peor que `cls_loss` de 0,5" | Tienen pesos distintos. Compara cada una consigo misma |
| "Mi pérdida es menor que la de otro proyecto" | Depende de tus datos, tus clases y los pesos. Para comparar está el mAP |
| "Pérdida 0 es la meta" | En train suele significar que memorizó |

## ✅ Comprueba que lo entendiste

- [ ] Calculo la pérdida de clase de una casilla que dice 0,5 cuando hay taza (respuesta: 0,693)
- [ ] Calculo la pérdida de caja con IoU de 0,8 (respuesta: 0,2)
- [ ] Explico por qué se empieza con confianzas de 0,01

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Quién responde por cada objeto](03-quien-responde-por-cada-objeto.md) | [Nano o small](05-nano-o-small.md) |
