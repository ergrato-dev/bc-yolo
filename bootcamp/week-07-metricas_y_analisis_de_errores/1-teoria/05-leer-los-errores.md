# Leer los errores

> Una nota dice cuánto falla el modelo. La lista de errores dice qué hacer mañana.

**Tiempo estimado**: 30 min

## 🎯 Objetivos

- Clasificar cada error por su causa visible
- Relacionar cada tipo con un arreglo
- Sospechar también de las etiquetas

## 1. Cinco tipos

![Cinco tipos de error](../0-assets/04-tipos-de-error.svg)

| Tipo | Regla | Qué suele indicar | Qué probar primero |
|---|---|---|---|
| **Omitido** | Objeto real sin pareja | Pocos ejemplos parecidos, objeto pequeño o tapado, umbral alto | Más fotos de ese caso |
| **Fondo** | Detección que casi no toca ningún objeto | Algo se parece a tu clase | Fotos sin objetos, con esas cosas que confunden |
| **Clase** | IoU de 0,5 o más con un objeto de otra clase | Dos clases parecidas o mal definidas | Más ejemplos de las dos; revisar la guía de etiquetado |
| **Ubicación** | Clase correcta e IoU entre 0,1 y 0,5 | Cajas etiquetadas con criterios distintos | Revisar etiquetas |
| **Repetida** | Clase correcta e IoU de 0,5 o más, con el objeto ya tomado | NMS no la quitó | Umbral de IoU de NMS |

Una detección puede cumplir varias reglas. Se decide en este orden: repetida, clase, ubicación y fondo.

La idea viene de **TIDE**, una herramienta de investigación que separa los errores para saber cuál conviene arreglar. Tu
versión es más corta.

## 2. Un fallo puede sumar dos veces

Si el modelo llama cuaderno a una taza y no la detecta como taza, la lista tiene un error de **clase** y un **omitido** en el
mismo lugar. Es un solo problema: al arreglarlo desaparecen los dos. Por eso se miran las fotos y no solo los totales.

## 3. La matriz de confusión

La **matriz de confusión** es una tabla que cruza la clase real con la que dijo el modelo. Ultralytics la dejó en
`runs/v1/confusion_matrix.svg`:

- **Columnas**: la clase real. **Filas**: la clase detectada.
- **Diagonal**: aciertos.
- **Columna `background`**: detecciones falsas sobre el fondo.
- **Fila `background`**: objetos omitidos.

Sirve para ver de un vistazo qué dos clases se confunden. No dice en qué foto: para eso está tu lista.

## 4. A veces se equivoca la etiqueta

Antes de culpar al modelo, mira la foto. Un "falso" con confianza de 0,95 muchas veces es un objeto real **que olvidaste
etiquetar**.

Anota esas fotos en el informe y **no corrijas `datasets/v1` ahora**. Si cambias las etiquetas, cambia la huella y ya no
puedes comparar tus notas con las de la semana 06. Las correcciones van juntas en el dataset v2, en la semana 10.

## 5. De la lista al plan

1. Ordena los tipos por cantidad.
2. Mira las fotos del más frecuente y busca qué comparten: luz, tamaño, ángulo o sesión.
3. Escribe una causa que se pueda comprobar: "las cintas se pierden con poca luz", no "el modelo es malo".
4. Propón **un** cambio por causa y anota cuántos errores ataca.

**Con pocos errores, no generalices.** Tres fallos en la misma foto son un caso, no una tendencia.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "Entreno más épocas y ya" | No agrega ejemplos del caso que falla |
| "Reviso los errores en test" | Test dejaría de ser imparcial. Se mira val |
| "Quito de val las fotos que fallan" | Sube la nota y el sistema sigue fallando |

## ✅ Comprueba que lo entendiste

- [ ] Clasifico una caja con IoU de 0,3 sobre un objeto de su clase (respuesta: ubicación)
- [ ] Sé dónde aparecen los omitidos en la matriz de confusión
- [ ] Explico por qué no corrijo las etiquetas esta semana

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Elegir el umbral](04-elegir-el-umbral.md) | [Práctica 01 — Contar aciertos](../2-practicas/01-contar-aciertos.md) |
