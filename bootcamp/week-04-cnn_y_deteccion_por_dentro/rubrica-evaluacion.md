# Rúbrica de evaluación — Semana 04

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
| 📦 Producto | 30 % | `check_week.py 04` y calidad del informe |

## 🧠 Conocimiento (30 %)

Responde por escrito antes de abrir cada respuesta.

**1.** Una entrada de 64 × 64 pasa por una convolución con kernel 3, padding 1 y stride 2. ¿Cuánto mide la salida?

<details>
<summary>Respuesta</summary>

(64 + 2 − 3) / 2 + 1 = 31,5 + 1. La división se redondea hacia abajo: 31 + 1 = 32. La salida mide 32 × 32.

</details>

**2.** ¿Cuántos parámetros tiene una convolución de 3 × 3 con 3 canales de entrada y 8 kernels? ¿Cambia si la foto es más grande?

<details>
<summary>Respuesta</summary>

(3 × 3 × 3 + 1) × 8 = 224. No cambia: los mismos pesos recorren toda la foto.

</details>

**3.** Tres convoluciones de 3 × 3 con stride 1, seguidas. ¿Cuál es el campo receptivo?

<details>
<summary>Respuesta</summary>

1 + 2 + 2 + 2 = 7. Cada valor final ve 7 × 7 píxeles.

</details>

**4.** ¿Por qué la red aplanada falla al mover la figura 4 píxeles y la CNN no?

<details>
<summary>Respuesta</summary>

La aplanada tiene un peso por posición: la figura movida cae en otros pesos. La CNN aplica los mismos kernels
en toda la foto y guarda el máximo, esté donde esté.

</details>

**5.** La salida de un detector tiene forma (9, 8400). ¿Cuántas clases tiene?

<details>
<summary>Respuesta</summary>

9 − 4 de la caja = 5 clases.

</details>

**6.** Calcula el IoU de (0, 0, 4, 4) y (2, 2, 6, 6).

<details>
<summary>Respuesta</summary>

Intersección: 2 × 2 = 4. Unión: 16 + 16 − 4 = 28. IoU = 4 / 28 = 0,14.

</details>

**7.** Tu detector muestra dos cajas casi iguales sobre la misma taza, las dos con confianza alta. ¿Qué umbral revisas?

<details>
<summary>Respuesta</summary>

El de IoU: es demasiado alto y no las considera repetidas. Subir el de confianza no ayuda, porque las dos lo
superan.

</details>

**8.** Dos botellas juntas aparecen como una sola. Con umbral 0,5, ¿qué pudo pasar y cómo lo compruebas?

<details>
<summary>Respuesta</summary>

Sus cajas tienen un IoU mayor que 0,5 y NMS borró una. Se comprueba mirando las cajas antes de NMS: si hay
propuestas para las dos, fue NMS; si no, el modelo no vio la segunda.

</details>

## 💪 Desempeño (40 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Convolución (10) | Calcula a mano una salida y su tamaño | Las pruebas pasan | Las pruebas fallan |
| CNN (10) | Explica la diferencia al mover las figuras y calcula el campo receptivo | Entrena y compara | No entrena |
| Salida del detector (10) | Explica las 8400 casillas y las dos cabezas | Obtiene las cajas repetidas | No obtiene cajas |
| IoU y NMS (10) | Resuelve los tres umbrales en papel | Resuelve uno o dos | Ninguno |

## 📦 Producto (30 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Comprobación (15) | 14 de 14 | De 10 a 13 | Menos de 10 |
| Informe (10) | Justifica el umbral con sus fotos y explica un fallo de NMS | Presenta las cantidades sin interpretarlas | Datos ausentes o copiados de la guía |
| Pruebas (5) | Cada prueba propia muestra su cuenta | Pasan, sin explicar los números | Faltan pruebas |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Proyecto — Módulo boxes](3-proyecto/README.md) | [eBooks gratuitos — Semana 04](4-recursos/ebooks-free/README.md) |
