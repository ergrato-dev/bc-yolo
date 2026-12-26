# IoU y NMS

> Dos cajas casi iguales, ¿son un objeto o dos? Un número y un umbral lo deciden.

**Tiempo estimado**: 40 min

## 🎯 Objetivos

- Calcular a mano el IoU de dos cajas
- Ejecutar NMS paso a paso en papel
- Anticipar qué falla con un umbral muy bajo o muy alto

## 1. IoU: cuánto se parecen dos cajas

**IoU** (*intersection over union*) es el área que comparten dividida entre el área que cubren juntas. Va
de 0, no se tocan, a 1, son iguales.

![Intersección y unión de dos cajas, y una ronda de NMS](../0-assets/04-iou-nms.svg)

Con A = (0, 0, 10, 10) y B = (5, 0, 15, 10):

```text
ancho común  = min(10, 15) - max(0, 5) = 5
alto común   = min(10, 10) - max(0, 0) = 10
intersección = 5 x 10 = 50
unión        = 100 + 100 - 50 = 150        se resta una vez lo que se contó dos veces
IoU          = 50 / 150 = 0,33
```

Comparten la mitad de cada caja y el IoU es solo 0,33. Es más exigente de lo que parece.

**La trampa**: si las cajas están separadas, la resta da negativo. Con dos cajas separadas en diagonal, el
ancho y el alto son negativos y su producto es **positivo**: aparece una intersección que no existe. Por eso
se cambia todo negativo por 0 **antes** de multiplicar.

## 2. NMS: quedarse con la mejor

**NMS** (*non-maximum suppression*, supresión de no máximos) borra las repetidas:

1. Ordena las cajas de mayor a menor confianza.
2. Conserva la primera.
3. Borra las que tengan con ella un IoU mayor que el umbral.
4. Repite con las que quedan.

Cinco propuestas para dos tazas que están juntas, con umbral 0,5:

| Caja | Confianza | IoU con A | IoU con C | Resultado |
|:--:|:--:|:--:|:--:|---|
| A | 0,90 | — | — | Se conserva |
| B | 0,80 | 0,85 | — | Borrada por A |
| C | 0,75 | 0,18 | — | Se conserva |
| D | 0,60 | 0,14 | 0,85 | Borrada por C |
| E | 0,30 | 0,79 | — | Borrada por A |

Quedan A y C: dos tazas.

## 3. Por clase

Una persona sentada tapa buena parte de su silla. Sus cajas se solapan mucho y son dos objetos distintos.
Por eso NMS se aplica **a cada clase por separado**.

## 4. El umbral es una decisión

| Umbral de IoU | Qué pasa | Fallo típico |
|:--:|---|---|
| Muy bajo | Borra cajas que apenas se tocan | Pierde objetos juntos |
| Muy alto | Solo borra cajas casi idénticas | Quedan repetidas |

NMS no sabe cuántos objetos hay. Si dos tazas se tapan tanto que sus cajas superan el umbral, borra una
taza real. **Ningún umbral arregla todos los casos.** En tu informe buscas cuál le conviene a tu dominio.

No confundas los dos umbrales: el de **confianza** mira una caja sola; el de **IoU** compara dos.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Cajas lejanas con IoU mayor que 0 | No cambiaste los negativos por 0 | `max(valor, 0)` en ancho y alto, por separado |
| IoU mayor que 1 | La unión no resta la intersección, o la caja no es xyxy | Revisa el formato |
| Desaparece un objeto tapado por otro de distinta clase | NMS sin separar por clase | Aplícalo clase por clase |

## ✅ Comprueba que lo entendiste

- [ ] Calculo el IoU de (0, 0, 10, 10) y (0, 0, 5, 5) (respuesta: 0,25)
- [ ] Repito la tabla con umbral 0,1 (respuesta: solo queda A)
- [ ] Repito la tabla con umbral 0,9 (respuesta: quedan las cinco)

---

| ← Anterior | Siguiente → |
|:---|---:|
| [De clasificar a detectar](03-de-clasificar-a-detectar.md) | [Práctica 01 — Una convolución a mano](../2-practicas/01-una-convolucion-a-mano.md) |
