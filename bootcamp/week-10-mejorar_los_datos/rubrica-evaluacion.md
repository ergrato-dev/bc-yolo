# Rúbrica de evaluación — Semana 10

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
| 📦 Producto | 30 % | `check_week.py 10` y calidad del informe |

## 🧠 Conocimiento (30 %)

Responde por escrito antes de abrir cada respuesta.

**1.** Tu clase escasa tiene un tercio de las cajas de las demás, pero su AP es igual. ¿Qué haces?

<details>
<summary>Respuesta</summary>

Nada por ahora. El desbalance importa si produce errores. Conviene dedicar el tiempo a la condición que sí falla.

</details>

**2.** Un objeto mide 120 píxeles en una foto de 4000 × 3000. ¿Con cuántos llega a una entrada de 640? ¿Es pequeño?

<details>
<summary>Respuesta</summary>

120 × 640 / 4000 = 19,2 píxeles. Si su otro lado es parecido, su área es menor que 32 × 32: es pequeño.

</details>

**3.** ¿Por qué `tiles.py` descarta una caja que toca un borde interior del recorte?

<details>
<summary>Respuesta</summary>

Es probable que sea un pedazo del objeto. Si el solape es mayor que el objeto, el vecino lo ve entero y no se pierde nada.

</details>

**4.** `tape measure` no encontró nada y `yellow box` encontró 14 de 16. ¿Por qué?

<details>
<summary>Respuesta</summary>

El modelo compara el texto con lo que se ve. Los dibujos parecen cajas amarillas, no las cintas métricas de las fotos con las que aprendió.

</details>

**5.** Calcula la duda de una foto con confianzas 0,95 y 0,40.

<details>
<summary>Respuesta</summary>

Las dudas son 0,10 y 0,80. La de la foto es la mayor: 0,80.

</details>

**6.** ¿Por qué se reserva una parte de la selección al azar?

<details>
<summary>Respuesta</summary>

El modelo no duda de los errores que comete con mucha confianza. Al azar pueden aparecer.

</details>

**7.** Agregas fotos y vuelves a ejecutar `dataset.py` con todas. ¿Qué se rompe?

<details>
<summary>Respuesta</summary>

Las sesiones se reparten otra vez: cambia val y las notas nuevas no se pueden comparar con las anteriores. Además, fotos que eran de val pueden pasar a train.

</details>

**8.** `data_v2` ganó en `hard`. ¿Demuestra que fue por las fotos oscuras?

<details>
<summary>Respuesta</summary>

No. También hay más fotos y más pasos por época. Demuestra que v2 produjo mejores modelos en esa prueba.

</details>

## 💪 Desempeño (40 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Diagnóstico (10) | Une un error concreto con lo que falta en train y toma fotos para eso | Presenta la tabla de `audit.py` y la explica | Toma fotos sin mirar errores |
| Recortes (10) | Elige el solape según sus objetos y explica cuándo empeora | Mide las dos formas y compara el tiempo | No sabe qué hace el solape |
| Vocabulario abierto (10) | Compara frases y decide con sus propias medidas | Ejecuta el programa y lee el resultado | Concluye mirando una foto |
| Selección (10) | Explica por qué el modelo duda en tres fotos concretas | Explica duda, tope y azar | Cambió la selección a mano |

## 📦 Producto (30 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Comprobación (15) | 14 de 14 | De 10 a 13 | Menos de 10 |
| Informe (10) | Une diagnóstico, fotos nuevas y resultado, y propone qué tomar después | Presenta las tablas y la decisión | Sin decisión, o con datos inventados |
| Honestidad (5) | Separa lo medido de lo supuesto. "v2 no mejoró" vale lo mismo que una mejora | — | Cambió la regla, el plan o val después de ver las notas |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Proyecto — Un dataset v2 con mejora medida](3-proyecto/README.md) | [eBooks gratuitos — Semana 10](4-recursos/ebooks-free/README.md) |
