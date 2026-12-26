# Rúbrica de evaluación — Semana 05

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
| 📦 Producto | 30 % | `check_week.py 05` y calidad del informe |

## 🧠 Conocimiento (30 %)

Responde por escrito antes de abrir cada respuesta.

**1.** Tienes 80 fotos de tazas en tu cocina, todas de día. ¿Qué cambias antes de tomar más?

<details>
<summary>Respuesta</summary>

La variedad: otros lugares, otra luz y otros ejemplares. Más fotos iguales enseñan casi lo mismo y el modelo puede
aprender la cocina en lugar de la taza.

</details>

**2.** ¿Para qué sirve una foto sin ninguno de tus objetos? ¿Cómo es su archivo de etiquetas?

<details>
<summary>Respuesta</summary>

Enseña a no detectar donde no hay nada y reduce falsas alarmas. Su archivo `.txt` existe y está vacío.

</details>

**3.** ¿Por qué se gira la foto antes de borrar los metadatos?

<details>
<summary>Respuesta</summary>

La orientación está en los metadatos. Si los borras primero, se pierde la nota y la foto queda acostada para siempre.

</details>

**4.** Ejecutas `docker compose down`. ¿Perdiste las etiquetas? ¿Y con `down -v`?

<details>
<summary>Respuesta</summary>

Con `down`, no: están en el volumen. Con `-v` se borran los volúmenes y las etiquetas se pierden.

</details>

**5.** ¿Qué cambia entre `127.0.0.1:8080:8080` y `8080:8080`?

<details>
<summary>Respuesta</summary>

El primero solo acepta conexiones de tu equipo. El segundo, de cualquiera en tu red.

</details>

**6.** Comparas dos etiquetados: IoU medio 0,91 y siete cajas sin pareja en 16 fotos. ¿Qué parte de la guía corriges?

<details>
<summary>Respuesta</summary>

Qué objetos se etiquetan: las cajas sueltas son desacuerdos sobre si algo cuenta. Los bordes están bien, como
muestra el IoU.

</details>

**7.** Traduce `1 0.5 0.25 0.2 0.1` para una foto de 1000 × 800. ¿Dónde está la caja?

<details>
<summary>Respuesta</summary>

Centro en (500, 200), 200 de ancho y 80 de alto. Va de (400, 160) a (600, 240). La clase es la segunda de la
lista, porque se cuenta desde 0.

</details>

**8.** Un compañero repartió sus fotos al azar, una por una, y obtuvo un resultado excelente en val. ¿Le crees?

<details>
<summary>Respuesta</summary>

No. Fotos de la misma sesión están en train y en val: hay fuga. Debe repartir sesiones completas y medir de nuevo.

</details>

## 💪 Desempeño (40 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Captura (10) | Ocho sesiones distintas de verdad y fotos sin objetos | Ocho sesiones parecidas | Menos de ocho |
| Docker (10) | Explica imagen, volumen y puerto con su `compose.yaml` | Label Studio funciona solo en su equipo | Abierto a la red, o no funciona |
| Etiquetado (10) | Cajas ajustadas y todos los objetos marcados | Algunas cajas flojas | Objetos sin etiquetar |
| Consistencia (10) | Mide, encuentra la causa y corrige la guía | Mide y no corrige | No compara |

## 📦 Producto (30 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Comprobación (15) | 16 de 16 | De 12 a 15 | Menos de 12 |
| Informe (10) | Nombra una debilidad concreta y el fallo que espera | Presenta las cantidades sin interpretarlas | Datos ausentes o copiados de la guía |
| Privacidad (5) | Ningún dato personal, y sabe dónde está cada copia | — | Aparece un dato personal, o hay fotos o claves en git |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Proyecto — Dataset v1](3-proyecto/README.md) | [eBooks gratuitos — Semana 05](4-recursos/ebooks-free/README.md) |
