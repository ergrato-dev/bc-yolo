# El entrenamiento de un detector

> El ciclo es el de la semana 03: predecir, medir el error y ajustar. Cambia lo que se mide y la cantidad de opciones.

**Tiempo estimado**: 30 min

## 🎯 Objetivos

- Relacionar cada pérdida de un detector con lo que falla
- Leer una fila del entrenamiento
- Decidir épocas, lote y tamaño de imagen

## 1. Dos preguntas, varias pérdidas

Un clasificador responde qué hay. Un detector responde además dónde. Por eso suma varias pérdidas:

| Columna | Qué castiga |
|---|---|
| `cls_loss` | Confundir la clase, o ver un objeto donde no hay |
| `box_loss` | Que la caja se superponga poco con la real. Usa el IoU de la semana 04 |
| `l1_loss` | La distancia entre los bordes de la caja predicha y la real |

Cada una se calcula en train y en val. Los valores no tienen un máximo ni son porcentajes: importa **si bajan**, no
cuánto valen. En la semana 08 las programas.

## 2. La nota: mAP

La pérdida sirve para ajustar pesos, pero no dice si el detector es útil. Para eso está el **mAP** (*mean Average
Precision*): una nota de 0 a 1 que sube cuando el modelo encuentra los objetos, no inventa otros y acierta la clase.

- **mAP50**: acepta una caja si su IoU con la real es de al menos 0,5. Es tolerante con los bordes.
- **mAP50-95**: promedia diez exigencias, de 0,5 a 0,95. Pide cajas ajustadas, y siempre es menor o igual.

Con esto basta para comparar entrenamientos. En la semana 07 lo calculas a mano. Ultralytics guarda como mejor modelo el
de la época con mayor **mAP50-95** en val.

## 3. Leer una época

```text
  Epoch  GPU_mem  box_loss  cls_loss   l1_loss  Instances  Size
   7/12       0G    0.9765     2.644  0.008794          3   320

  Class   Images  Instances   Box(P        R   mAP50  mAP50-95)
    all       20         37    0.77    0.921   0.891      0.688
```

La primera parte es el entrenamiento: época 7 de 12, memoria de la GPU (0 porque se usó la CPU), pérdidas, objetos del
último lote y tamaño de imagen. La segunda es la validación: 20 fotos, 37 objetos, *precision* (P), *recall* (R) y las dos
notas.

## 4. Las opciones que sí decides

| Opción | Qué es | Punto de partida |
|---|---|---|
| `epochs` | Vueltas a los datos | 100 |
| `patience` | Épocas sin mejorar antes de parar | 30 |
| `imgsz` | Lado de la imagen que entra a la red | 640. Con 320 va más rápido, pero los objetos pequeños se pierden |
| `batch` | Fotos por paso | 16. Si la GPU se queda sin memoria, 8 |
| `seed` | Semilla del azar | 0, y se anota |

Parar cuando la nota deja de mejorar se llama **parada temprana** (*early stopping*). Ahorra horas y no te hace perder el
mejor modelo, que ya está guardado.

Ultralytics tiene más de cien opciones. **No las toques todavía.** Con `optimizer=auto` elige el método de ajuste y la tasa
de aprendizaje, y lo escribe:

```text
optimizer: AdamW(lr=0.001429, momentum=0.9)
```

Cambiar varias opciones a la vez impide saber cuál ayudó. En la semana 09 las pruebas con método.

## 5. Fotos que cambian en cada época

![Una foto y sus variaciones de entrenamiento](../0-assets/02-aumentos.svg)

Durante el entrenamiento, cada foto se altera al azar: color, tamaño, posición, reflejo horizontal. También se unen
cuatro fotos en un **mosaico**. Es el **aumento de datos** (*data augmentation*): el modelo no ve dos veces la misma imagen
y le cuesta más memorizar.

- Solo se aplica en train. En val las fotos van sin alterar.
- El mosaico se apaga en las 10 últimas épocas, para terminar con fotos normales. Por eso las pérdidas de train
  suelen dar un salto ahí.
- El reflejo horizontal es un problema si **izquierda y derecha significan cosas distintas** en tus clases, como una
  flecha o un texto. Anótalo: se apaga con `fliplr=0`.

## 6. Lo que deja un entrenamiento

| Archivo | Contenido |
|---|---|
| `weights/best.pt` | El modelo de la mejor época: el que usas |
| `weights/last.pt` | El de la última: sirve para reanudar |
| `results.csv` y `results.svg` | Las medidas de cada época y sus gráficas |
| `args.yaml` | Todas las opciones, también las que no elegiste |
| `train_batch0.jpg` | Lo que vio la red, con tus cajas |
| `val_batch0_labels.jpg` y `val_batch0_pred.jpg` | Tus etiquetas y sus predicciones, para comparar |

Estos `.jpg` son fotos tuyas. `runs/` está en `.gitignore` desde la semana 01.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `CUDA out of memory` | El lote no cabe en la GPU | Baja `batch` a 8 |
| La nota es 0 en las primeras épocas | Aún no hay detecciones seguras | Espera 10 épocas antes de preocuparte |
| La nota sigue en 0 al final | Etiquetas mal ubicadas, o tasa demasiado alta | Mira `train_batch0.jpg` |

## ✅ Comprueba que lo entendiste

- [ ] `cls_loss` baja y `box_loss` no: digo qué parte aprende y cuál no (respuesta: reconoce la clase, pero ubica mal la
  caja)
- [ ] Explico por qué mAP50-95 nunca supera a mAP50
- [ ] Sé si el reflejo horizontal es válido en mi dominio

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Partir de lo aprendido](01-partir-de-lo-aprendido.md) | [Leer las curvas de un detector](03-leer-las-curvas-de-un-detector.md) |
