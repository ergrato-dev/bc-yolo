# Rúbrica de evaluación — Semana 08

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
| 📦 Producto | 30 % | `check_week.py 08` y calidad del informe |

## 🧠 Conocimiento (30 %)

Responde por escrito antes de abrir cada respuesta.

**1.** Tu modelo reconoce bien los objetos grandes y pierde los pequeños. ¿Qué mapa revisas y qué opción pruebas primero?

<details>
<summary>Respuesta</summary>

El de stride 8, de 80 × 80 con entrada de 640. Primero se revisa que no estés usando una entrada de 320, que lo deja en 40 × 40.

</details>

**2.** ¿Para qué une el cuello el mapa de 20 × 20 con el de 40 × 40?

<details>
<summary>Respuesta</summary>

El de 20 × 20 sabe mejor qué hay, porque cada valor vio mucha foto. El de 40 × 40 sabe mejor dónde está. Unidos, cada casilla tiene las dos cosas.

</details>

**3.** ¿Cuántos parámetros tiene un `Conv` de YOLO de 32 a 64 canales con kernel de 3 × 3?

<details>
<summary>Respuesta</summary>

32 × 64 × 9 = 18 432 de la convolución, sin sesgo, más 64 × 2 = 128 de la normalización: 18 560.

</details>

**4.** Una caja etiquetada no contiene el centro de ninguna casilla. ¿Qué aprende la red de ese objeto, con la asignación de la práctica 02?

<details>
<summary>Respuesta</summary>

Nada. Ninguna casilla responde por él y todas reciben la orden de decir "fondo". YOLO lo evita agrandando las cajas muy pequeñas para elegir candidatas.

</details>

**5.** ¿Por qué la cabeza uno a uno no necesita NMS?

<details>
<summary>Respuesta</summary>

Porque en el entrenamiento una sola casilla responde por cada objeto y las vecinas aprenden a decir "nada". No hay repetidas que borrar.

</details>

**6.** Una casilla de fondo tiene una caja muy equivocada. ¿Cuánto suma a la pérdida de caja?

<details>
<summary>Respuesta</summary>

Cero. La caja solo se corrige en las casillas positivas. Si además dice una confianza alta, sí suma en la pérdida de clase.

</details>

**7.** Nano da 0,61 de mAP50-95 y small, 0,62, con un entrenamiento de cada uno. ¿Concluyes que small es mejor?

<details>
<summary>Respuesta</summary>

No. Una diferencia así puede salir solo de cambiar la semilla. Haría falta repetir los entrenamientos o tener más fotos en val. Mientras tanto, se elige el más rápido.

</details>

**8.** ¿Por qué se descartan las primeras pasadas al medir la velocidad?

<details>
<summary>Respuesta</summary>

La primera reserva memoria y prepara la red, así que tarda más. Tu sistema solo paga ese costo una vez, al arrancar.

</details>

## 💪 Desempeño (40 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Recorrido (10) | Señala las tres partes en la tabla y calcula una capa a mano | Ejecuta el programa y nombra las partes | Confunde cuello y cabeza |
| Asignación (10) | Resuelve la cuadrícula en papel y explica el empate | Llega al resultado con ayuda del programa | No distingue casilla positiva de fondo |
| Mini-detector (15) | Explica el código por partes y la medida sin cuello | Lo entrena y lee las pérdidas | No funciona, o no sabe qué hace |
| Velocidad (5) | Mide dos veces y explica la variación | Presenta los números | Midió mientras entrenaba |

## 📦 Producto (30 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Comprobación (15) | 13 de 13 | De 10 a 12 | Menos de 10 |
| Informe (10) | Decisión con un límite real de tiempo y fotos concretas | Decide solo con el mAP | Sin decisión, o con datos inventados |
| Honestidad (5) | Dice qué no puede afirmar con un solo entrenamiento | — | Cambió opciones hasta que ganó el modelo que prefería |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Proyecto — Nano contra small](3-proyecto/README.md) | [eBooks gratuitos — Semana 08](4-recursos/ebooks-free/README.md) |
