# Rúbrica de evaluación — Semana 02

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
| 📦 Producto | 30 % | `check_week.py 02` y calidad del informe |

## 🧠 Conocimiento (30 %)

Responde por escrito antes de abrir cada respuesta.

**1.** Una foto mide 1920 × 1080. ¿Qué escala y qué margen da un *letterbox* a 640?

<details>
<summary>Respuesta</summary>

Escala 640 / 1920 = 0,333. Queda en 640 × 360. Sobran 280 píxeles de alto: 140 arriba y 140 abajo.

</details>

**2.** ¿Por qué se toma la escala menor y no la mayor?

<details>
<summary>Respuesta</summary>

Con la mayor, uno de los lados quedaría más grande que el cuadrado y la foto no cabría.

</details>

**3.** Tus cajas salen corridas hacia abajo, siempre la misma distancia. ¿Qué olvidaste?

<details>
<summary>Respuesta</summary>

Restar el margen superior antes de dividir entre la escala.

</details>

**4.** Recibes `0.5, 0.5, 0.2, 0.1` para una foto de 1000 × 500. ¿Cuáles son las esquinas?

<details>
<summary>Respuesta</summary>

Centro (500, 250), ancho 200 y alto 50. Esquinas: (400, 225) y (600, 275).

</details>

**5.** Un programa termina con normalidad, muestra advertencias `Failed to write frame` y el video no
contiene fotogramas. ¿Cuál es la primera sospecha?

<details>
<summary>Respuesta</summary>

El tamaño declarado en `VideoWriter` no coincide con el de los fotogramas, casi siempre por escribir
`(alto, ancho)`. OpenCV descarta esos fotogramas sin lanzar una excepción.

</details>

**6.** ¿Por qué se descarta el primer fotograma al medir y se usa la mediana?

<details>
<summary>Respuesta</summary>

El primero incluye la preparación del modelo. La mediana casi no cambia por una pausa puntual del
sistema, y el promedio sí.

</details>

**7.** Un objeto se mueve 8 píxeles por fotograma y detectas cada 5. ¿Cuál es el atraso máximo? ¿Es
aceptable?

<details>
<summary>Respuesta</summary>

8 × 4 = 32 píxeles. Depende del tamaño: es poco para un objeto de 300 píxeles y demasiado para uno de
30.

</details>

**8.** ¿Qué ventaja tiene JSONL frente a un único JSON para registrar un video largo?

<details>
<summary>Respuesta</summary>

Cada línea es independiente. Si el proceso se corta, lo escrito sigue siendo válido, y se puede leer
línea por línea sin cargar todo en memoria.

</details>

## 💪 Desempeño (40 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Letterbox (10) | Calcula a mano y explica el regreso | Las pruebas pasan | Las pruebas fallan |
| Formatos (10) | Reconoce un formato ajeno y lo justifica | Convierte con sus funciones | Confunde centro y esquina |
| Video (10) | Explica el error de tamaño que provocó | Lee los 90 fotogramas | No lee el video |
| Velocidad (10) | Elige N por tiempo y por movimiento | Presenta sus medianas | Copia los números de la guía |

## 📦 Producto (30 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Comprobación (15) | 11 de 11 | De 8 a 10 | Menos de 8 |
| Informe (10) | Tres fallos con segundo y causa observable | Tres fallos sin causa clara | Menos de tres |
| Privacidad (5) | Ninguna persona ni dato personal en el video | — | Aparece un dato personal, o hay videos en git |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Proyecto — Visor de detecciones](3-proyecto/README.md) | [eBooks gratuitos — Semana 02](4-recursos/ebooks-free/README.md) |
