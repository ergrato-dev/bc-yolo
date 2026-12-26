# Rúbrica de evaluación — Semana 07

> Se aprueba con un **mínimo del 70 % en cada evidencia**, no en el promedio.

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Condición para evaluar:** la entrega incluye `USO-IA.md` completo, según la
> [política de uso de IA](../../docs/uso-de-ia.md). Si falta, se devuelve sin nota y se puede corregir una vez. Ocultar
> el uso de IA se trata como plagio. Declararlo no baja la nota.
<!-- uso-ia:fin -->

## 📊 Distribución

| Evidencia | Peso | Instrumento |
|---|:--:|---|
| 🧠 Conocimiento | 30 % | 8 preguntas |
| 💪 Desempeño | 40 % | Prácticas 01 a 04 |
| 📦 Producto | 30 % | `check_week.py 07` y calidad del informe |

## 🧠 Conocimiento (30 %)

Responde por escrito antes de abrir cada respuesta.

**1.** Hay 12 objetos y el modelo da 10 detecciones, con 8 aciertos. ¿Precisión y recall?

<details>
<summary>Respuesta</summary>

Precisión 8/10 = 0,80. Recall 8/12 = 0,67. Hay 2 falsos y 4 omitidos.

</details>

**2.** Dos cajas de taza, con confianza 0,9 y 0,8, están sobre la misma taza. ¿Cuántos aciertos hay?

<details>
<summary>Respuesta</summary>

Uno. La de 0,9 elige primero y toma el objeto. La de 0,8 es una detección falsa, de tipo repetida.

</details>

**3.** Subes el umbral de 0,25 a 0,60. ¿Qué pasa con el recall? ¿Puede subir?

<details>
<summary>Respuesta</summary>

Baja o se queda igual. No puede subir: aceptar menos detecciones no encuentra objetos nuevos.

</details>

**4.** Una clase tiene AP50 de 1,00 y aun así tu sistema pierde objetos. ¿Cómo es posible?

<details>
<summary>Respuesta</summary>

El AP mira el orden, no la confianza. Los aciertos están por encima de todos los falsos, pero algunos no llegan al umbral que usas.

</details>

**5.** El modelo A tiene mAP50 de 0,90 y mAP50-95 de 0,45. ¿Qué te dice?

<details>
<summary>Respuesta</summary>

Encuentra los objetos, pero sus cajas no ajustan bien. Para contar puede servir; para medir tamaños, no.

</details>

**6.** En tu dominio, un omitido cuesta 10 veces más que un falso. ¿Usas el umbral con mejor F1?

<details>
<summary>Respuesta</summary>

No. El F1 trata igual los dos errores. Se elige el umbral con menor costo, que aquí será más bajo.

</details>

**7.** Un "falso" tiene confianza de 0,96 y en la foto hay una taza sin etiquetar. ¿Qué haces?

<details>
<summary>Respuesta</summary>

Se anota como etiqueta equivocada. No se corrige `datasets/v1`, porque cambiaría la huella y las notas ya no serían comparables. Va al dataset v2.

</details>

**8.** ¿Por qué `evaluate.py` no permite medir en test?

<details>
<summary>Respuesta</summary>

Con val eliges época y umbral, y miras errores. Si hicieras lo mismo con test, dejaría de ser una medida imparcial. Se usa una sola vez, al final.

</details>

## 💪 Desempeño (40 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Conteo (10) | Resuelve el ejemplo en papel y explica cada falso | Llega al resultado con ayuda del programa | No distingue falso de omitido |
| Curva y AP (10) | Calcula el área a mano y explica la diferencia con Ultralytics | Ejecuta `score.py` y lee la tabla | No sabe qué mide el AP |
| Fotos difíciles (10) | Predice, mide y relaciona la caída con su dominio | Presenta los números | No crea `datasets/hard` |
| Umbral (10) | Costos escritos antes de la tabla y cuenta a mano | Usa los costos del ejemplo | Deja 0,25 sin justificar |

## 📦 Producto (30 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Comprobación (15) | 14 de 14 | De 10 a 13 | Menos de 10 |
| Informe (10) | Causas con foto y plan con cantidad de errores | Cuenta los tipos sin buscar causas | Datos ausentes o inventados |
| Honestidad (5) | Informa las etiquetas equivocadas y no tocó val ni test | — | Quitó fotos de val o midió en test |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Proyecto — Informe de errores](3-proyecto/README.md) | [eBooks gratuitos — Semana 07](4-recursos/ebooks-free/README.md) |
