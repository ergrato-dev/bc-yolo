# Leer las curvas de un detector

> Las curvas dicen si seguir entrenando, conseguir más fotos o buscar un error. Solo hay que saber qué mirar primero.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Leer juntas la pérdida de train, la de val y la nota
- Reconocer cuatro situaciones y saber qué hacer en cada una
- Desconfiar de un número suelto

## 1. Tres curvas a la vez

![Curvas de tres entrenamientos reales](../0-assets/03-curvas.svg)

En la semana 03 comparaste la pérdida de train con la de val. Un detector agrega la nota, mAP50-95. Se miran en este
orden:

1. **¿La nota sube?** Es lo que te importa.
2. **¿La pérdida de train baja?** Si no baja, el problema es de aprendizaje: tasa, etiquetas o código.
3. **¿La de val la acompaña?** Si se separan, el modelo memoriza.

## 2. Cuatro situaciones

| Nota | Pérdida en train | Pérdida en val | Qué pasa | Qué haces |
|---|---|---|---|---|
| Sube y se estabiliza | Baja | Baja | Aprende bien | Usa `best.pt` |
| Todavía sube al final | Baja | Baja | **Subajuste**: le faltan épocas | Más épocas |
| Se estanca o baja | Baja | Sube | **Sobreajuste**: memoriza | Más fotos variadas, no más épocas |
| Cerca de 0 | Salta o sube | Cualquier valor | Tasa alta, o etiquetas mal puestas | Revisa `train_batch0.jpg` y la tasa |

El sobreajuste ya lo mediste en la semana 03: con 10 fotos por clase, train terminó en 0,006 y val en 0,665. En un
detector se ve igual, y el aumento de datos lo retrasa, pero no lo evita.

## 3. Una pérdida baja puede mentir

En el tercer entrenamiento de la figura, la pérdida de clase en val **termina en 0,03**, menor que la del modelo bueno, que
queda en 0,65. Su nota es 0. Los pesos se dañaron en las primeras épocas y desde entonces esa pérdida no significa nada:
en la época 5 superaba el billón y en la 10 era 0.

**Nunca elijas un modelo por un solo número.** Mira la nota, las tres curvas y las imágenes de `val_batch0_pred.jpg`.

## 4. Las curvas tiemblan

Con pocas fotos en val, encontrar o perder un solo objeto mueve la nota. En un val con 37 objetos, cada uno vale cerca de
0,03 de *recall*. Por eso:

- Mira la tendencia de 10 épocas, no la diferencia entre dos seguidas.
- No detengas un entrenamiento porque una época empeoró. De eso se encarga `patience`.
- Una ventaja de 0,02 entre dos modelos no demuestra cuál es mejor.

## 5. La época que se guarda

Ultralytics guarda `best.pt` cada vez que mAP50-95 iguala o supera su mejor valor. No es la última época ni la de menor
pérdida.

Como eliges esa época mirando val, la nota de val queda un poco inflada. La medida imparcial sale de **test**, y se usa una
sola vez, al final del bootcamp.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "Más épocas siempre ayudan" | Si val ya sube, más épocas memorizan más |
| "La nota de train es 0,99, funciona" | Es la nota de un examen con las respuestas a la vista |
| "Cambio la semilla hasta que suba" | Eliges el azar que más te conviene, no un modelo mejor |

## ✅ Comprueba que lo entendiste

- [ ] La nota sube todavía en la época 100: digo qué hago (respuesta: entrenar más épocas)
- [ ] Explico cómo una pérdida de 0,03 puede venir de un modelo inútil
- [ ] Sé por qué la nota de val está un poco inflada

---

| ← Anterior | Siguiente → |
|:---|---:|
| [El entrenamiento de un detector](02-el-entrenamiento-de-un-detector.md) | [Colab y los cortes](04-colab-y-los-cortes.md) |
