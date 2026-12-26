# Rúbrica de evaluación — Semana 03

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
| 📦 Producto | 30 % | `check_week.py 03` y calidad del informe |

## 🧠 Conocimiento (30 %)

Responde por escrito antes de abrir cada respuesta.

**1.** Una neurona tiene w = 3 y b = -2. ¿Qué responde con x = 1? ¿Se inclina por 0 o por 1?

<details>
<summary>Respuesta</summary>

z = 3 × 1 − 2 = 1. Es positivo, así que la sigmoide pasa de 0,5 (da 0,73) y se inclina por 1.

</details>

**2.** ¿Cuántos parámetros tiene una capa de 100 entradas y 20 neuronas?

<details>
<summary>Respuesta</summary>

100 × 20 pesos + 20 sesgos = 2020.

</details>

**3.** ¿Por qué se entrena con la pérdida y no con la exactitud?

<details>
<summary>Respuesta</summary>

La exactitud casi no cambia cuando un peso se mueve un poco, así que no indica hacia dónde ajustar. La
pérdida sí cambia.

</details>

**4.** Con w = 4, pendiente -0,5 y tasa 0,2, ¿cuál es el nuevo peso?

<details>
<summary>Respuesta</summary>

4 − 0,2 × (−0,5) = 4,1.

</details>

**5.** Tu programa no da errores, pero olvidaste `zero_grad`. ¿Qué está pasando?

<details>
<summary>Respuesta</summary>

Cada `backward` suma sus pendientes a las anteriores. Los pasos usan gradientes acumulados y no los del
lote actual.

</details>

**6.** La pérdida de entrenamiento es 0,006 y la de validación 0,665. ¿Qué ocurre y qué harías?

<details>
<summary>Respuesta</summary>

Sobreajuste: memorizó sus fotos. Conseguir más fotos variadas y guardar la época con menor pérdida de
validación.

</details>

**7.** Tomaste 20 fotos seguidas de la misma taza y las repartiste al azar. ¿Qué problema tiene la exactitud?

<details>
<summary>Respuesta</summary>

Hay fuga: las de validación son casi copias de las de entrenamiento. La exactitud sale más alta de lo
que sería con fotos de otra situación.

</details>

**8.** Tu modelo acierta el 85 %. El 80 % de la validación es de una sola clase, la más común también en
entrenamiento. ¿Es un buen resultado?

<details>
<summary>Respuesta</summary>

Es apenas 5 puntos mejor que responder siempre esa clase. Hay que revisar cuánto acierta en las demás.

</details>

## 💪 Desempeño (40 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Neurona (10) | Calcula a mano una salida y un paso | Las pruebas pasan | Las pruebas fallan |
| Autograd (10) | Explica el gradiente duplicado y el final engañoso de la tasa 100 | Obtiene los mismos gradientes | No coinciden |
| Ciclo (10) | Explica los cinco pasos sobre su código | Entrena con 90 % o más | No entrena |
| Curvas (10) | Diagnostica los cuatro casos sin ayuda | Diagnostica dos o tres | Uno o ninguno |

## 📦 Producto (30 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Comprobación (15) | 11 de 11 | De 8 a 10 | Menos de 8 |
| Informe (10) | Compara con la línea base, lee las curvas y explica los fallos | Presenta las medidas sin interpretarlas | Medidas ausentes o copiadas de la guía |
| Datos (5) | Validación de otra situación y sin datos personales | — | Aparece un dato personal, o hay fotos en git |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Proyecto — Clasificador de recortes](3-proyecto/README.md) | [eBooks gratuitos — Semana 03](4-recursos/ebooks-free/README.md) |
