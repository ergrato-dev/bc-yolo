# Rúbrica de evaluación — Semana 01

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
| 📦 Producto | 30 % | `check_week.py 01` y calidad del informe |

## 🧠 Conocimiento (30 %)

Responde por escrito antes de abrir cada respuesta.

**1.** Quieres saber cuántas sillas libres hay en un salón. ¿Clasificación, detección o segmentación?

<details>
<summary>Respuesta</summary>

Detección. Necesitas contar y ubicar cada silla. La clasificación da una etiqueta para toda la foto, y
la silueta de la segmentación no aporta nada a un conteo.

</details>

**2.** Una imagen tiene forma `(720, 1280, 3)`. ¿Cuál es el ancho y cómo lees el píxel x=100, y=50?

<details>
<summary>Respuesta</summary>

El ancho es 1280. El píxel se lee `image[50, 100]`: primero la fila (y) y después la columna (x).

</details>

**3.** Guardas una foto con `cv2.imwrite` y sale azulada. No hubo errores. ¿Qué pasó?

<details>
<summary>Respuesta</summary>

Entregaste un array en RGB a una función que espera BGR. El rojo y el azul quedaron intercambiados. No
hay error porque los números son válidos en cualquier orden.

</details>

**4.** ¿Qué significa cada número de `(1, 3, 640, 480)`?

<details>
<summary>Respuesta</summary>

Una foto en el lote, 3 canales, 640 de alto y 480 de ancho.

</details>

**5.** Bajas el umbral de 0,25 a 0,05. ¿Qué error tiende a aumentar y cuál a disminuir?

<details>
<summary>Respuesta</summary>

Tienden a aumentar los falsos, porque aceptas sospechas débiles, y a disminuir los omitidos.

</details>

**6.** `yolo26n` no detecta un extintor aunque ocupa media foto. ¿Bajar el umbral lo arregla?

<details>
<summary>Respuesta</summary>

No. El extintor no está entre las 80 clases de COCO, así que el modelo no puede nombrarlo. Hay que
etiquetar ejemplos y entrenar.

</details>

**7.** Un compañero te pasa un `modelo.pt` por chat. ¿Por qué no deberías abrirlo sin más?

<details>
<summary>Respuesta</summary>

Un `.pt` usa pickle, que puede ejecutar código al cargarse. Conviene descargarlo de la fuente oficial
y comparar su SHA-256.

</details>

**8.** Montas tu detector como servicio web público usando Ultralytics con AGPL-3.0. ¿Qué te pide la
licencia?

<details>
<summary>Respuesta</summary>

Ofrecer el código fuente de tu servicio a quienes lo usan, con la misma licencia. La alternativa es
comprar la licencia Enterprise o usar otro modelo.

</details>

## 💪 Desempeño (40 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Entorno (10) | Se instala con `--locked` y explica para qué sirve `uv.lock` | Se instala | No se instala |
| Imagen (10) | Explica cada cambio de `to_tensor.py` | Los programas corren | Confunde filas y columnas |
| Detección (10) | Interpreta cajas y confianza sin ayuda | Obtiene las 5 detecciones | No obtiene resultados |
| Umbral (10) | Compara predicción y resultado, y no generaliza de una foto | Completa las tablas | Tablas vacías o que no cuadran |

## 📦 Producto (30 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Comprobación (15) | 11 de 11 | De 8 a 10 | Menos de 8 |
| Informe (10) | Los conteos cuadran y cada fallo tiene una causa observable | Los conteos cuadran | Faltan fotos o no cuadran |
| Privacidad (5) | Ninguna persona ni dato personal en las fotos | — | Aparece un dato personal, o hay fotos en git |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Proyecto — Detector base de tu dominio](3-proyecto/README.md) | [eBooks gratuitos — Semana 01](4-recursos/ebooks-free/README.md) |
