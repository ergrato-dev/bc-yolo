# Rúbrica de evaluación — Semana 06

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
| 📦 Producto | 30 % | `check_week.py 06` y calidad del informe |

## 🧠 Conocimiento (30 %)

Responde por escrito antes de abrir cada respuesta.

**1.** Tu clase es "extintor", que no está en COCO. ¿Sirve partir de `yolo26n.pt`?

<details>
<summary>Respuesta</summary>

Sí. Se transfieren bordes, texturas y formas, que sirven para cualquier objeto. Solo la parte final, que da la
confianza de cada clase, empieza de nuevo.

</details>

**2.** La salida dice `Transferred 696/708 items`. ¿Hay un error?

<details>
<summary>Respuesta</summary>

No. Los 12 grupos que faltan dependen del número de clases: había 80 y ahora hay otras. Sería un problema si dijera
`0/708`.

</details>

**3.** La pérdida de train baja y la de val sube desde la época 20. ¿Qué pasa y qué modelo usas?

<details>
<summary>Respuesta</summary>

Memoriza las fotos de train. Se usa `best.pt`, el de la época con mejor nota en val. Para mejorar, más fotos variadas.

</details>

**4.** Un compañero obtuvo una pérdida en val casi igual a 0 y un mAP de 0. ¿Le crees a la pérdida?

<details>
<summary>Respuesta</summary>

No. El modelo se dañó y no detecta nada; con una tasa demasiado alta ocurre. La pérdida sola no dice si el detector
sirve: hay que mirar la nota y las imágenes.

</details>

**5.** Colab se cortó en la época 47 y los resultados estaban en Drive. ¿Qué perdiste?

<details>
<summary>Respuesta</summary>

Lo avanzado de la época que estaba a medias. `last.pt` tiene la última terminada, y desde ahí se reanuda.

</details>

**6.** ¿Por qué `train.py` no usa `resume=True` siempre?

<details>
<summary>Respuesta</summary>

Si el entrenamiento ya terminó, Ultralytics empieza otro con un dataset de ejemplo, sin dar error. Si no hay
`last.pt`, falla. `next_step` distingue los tres casos.

</details>

**7.** Con semilla 0 obtienes 0,61 y con semilla 1, 0,63. ¿La semilla 1 es mejor?

<details>
<summary>Respuesta</summary>

No se puede afirmar. Es la variación normal del azar. Elegir la semilla por la nota es ajustar el resultado a val.

</details>

**8.** Te envían un `best.pt` por mensaje. ¿Qué riesgo tiene abrirlo?

<details>
<summary>Respuesta</summary>

Está guardado con pickle y puede ejecutar código al abrirse. Solo se usan pesos propios o de una fuente oficial, con
su huella comprobada.

</details>

## 💪 Desempeño (40 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Ensayo (10) | Revisa cantidades y cajas, y explica qué ve en el mosaico | Entrena una época sin mirar las imágenes | No comprueba el dataset |
| Comparación (10) | Explica cada variante con sus números | Presenta los números sin interpretarlos | Cambia varias cosas a la vez |
| Corte (10) | Reanuda y explica qué hay en `last.pt` | Reanuda siguiendo los pasos | Empieza de nuevo |
| Colab o alternativa (10) | Resultados en Drive, tiempos medidos y entorno desconectado; o razón escrita para entrenar en su equipo | Entrena, sin medir tiempos | Pierde los resultados |

## 📦 Producto (30 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Comprobación (15) | 15 de 15 | De 11 a 14 | Menos de 11 |
| Informe (10) | Diagnóstico con números, conteo a mano y un fallo con su foto | Copia las notas sin diagnóstico | Datos ausentes o inventados |
| Privacidad (5) | Sabe dónde hay copias de sus fotos y ninguna está compartida | — | Carpeta de Drive compartida, o fotos o pesos en git |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Proyecto — Modelo v1](3-proyecto/README.md) | [eBooks gratuitos — Semana 06](4-recursos/ebooks-free/README.md) |
