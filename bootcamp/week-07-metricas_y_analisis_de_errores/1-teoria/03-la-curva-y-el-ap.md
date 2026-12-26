# La curva y el AP

> El mAP que viste en la semana 06 sale de una curva que puedes dibujar en papel.

**Tiempo estimado**: 30 min

## 🎯 Objetivos

- Construir la curva de precisión y recall con seis detecciones
- Calcular el AP a mano
- Decir qué promedian mAP50 y mAP50-95

## 1. Un umbral por cada detección

La teoría 02 terminó con un problema: precisión y recall dependen del umbral. Para comparar **modelos**, y no umbrales, se
prueban todos.

Hay 4 tazas reales. El modelo da 6 detecciones, ordenadas de mayor a menor confianza. En cada fila aceptas esa detección y
todas las anteriores:

| Confianza | ¿Acierta? | Aciertos | Aceptadas | Precisión | Recall |
|:--:|:--:|:--:|:--:|:--:|:--:|
| 0,9 | Sí | 1 | 1 | 1/1 = 1,00 | 1/4 = 0,25 |
| 0,8 | No | 1 | 2 | 1/2 = 0,50 | 0,25 |
| 0,7 | Sí | 2 | 3 | 2/3 = 0,67 | 0,50 |
| 0,6 | Sí | 3 | 4 | 3/4 = 0,75 | 0,75 |
| 0,5 | No | 3 | 5 | 3/5 = 0,60 | 0,75 |
| 0,4 | No | 3 | 6 | 3/6 = 0,50 | 0,75 |

El recall nunca llega a 1: una taza no la encontró con ninguna confianza.

## 2. La curva

![Curva de precisión y recall del ejemplo](../0-assets/02-curva-pr.svg)

Cada fila es un punto. La línea punteada tiene **dientes**: baja con cada falso y sube con cada acierto. Para quitarlos,
cada punto toma **la mejor precisión que queda a su derecha**. Tiene sentido: si con más recall consigues 0,75, nadie elegiría
quedarse con 0,67.

## 3. El AP es el área

El **AP** (*average precision*, precisión promedio) es el área bajo la línea continua:

- De recall 0 a 0,25: ancho 0,25 por alto 1,00 = 0,250
- De 0,25 a 0,75: ancho 0,50 por alto 0,75 = 0,375
- De 0,75 a 1: alto 0. Lo que no se encuentra no suma

Total: **0,625**.

Los programas no miden el área exacta. Leen la altura en 101 valores de recall (0, 0,01, 0,02... 1) y promedian: aquí da
0,629. Es la regla de COCO y la que usa Ultralytics.

## 4. Del AP al mAP

| Medida | Qué promedia |
|---|---|
| **AP50** | Una clase, con IoU de 0,5 |
| **mAP50** | Los AP50 de todas las clases. La *m* es de *mean*, media |
| **mAP50-95** | Lo mismo con diez exigencias, de 0,5 a 0,95, y se promedian |

Cada clase pesa **igual**, tenga 7 objetos o 700. Una clase con pocos objetos puede mover mucho el mAP: mira siempre la tabla
por clase.

**mAP50 alto y mAP50-95 bajo** significa que encuentra los objetos, pero no ajusta bien las cajas. Si solo cuentas objetos,
no importa. Si mides su tamaño, sí.

## 5. Lo que el AP no te dice

El AP mira el **orden** de las detecciones, no el valor de su confianza. En las fotos difíciles de la práctica 03, la taza
saca un AP50 de 1,000 y aun así, con umbral 0,25, algunas tazas se pierden: su confianza es baja, pero ninguna detección falsa
de taza la supera.

El AP compara modelos. **No elige el umbral ni dice cuántos errores vas a tener.** Eso viene en la teoría 04.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "mAP 0,60: acierta el 60 % de las veces" | Es un área promedio, no un porcentaje de aciertos |
| "Mi mAP es mayor que el de un artículo" | Solo se comparan notas de las **mismas fotos** |
| "Subo el umbral para mejorar el mAP" | Cortas la curva y el mAP baja. Se mide con casi todas las sospechas |

## ✅ Comprueba que lo entendiste

- [ ] Repito la tabla de la sección 1 sin mirar
- [ ] Digo qué pasa con el AP si la detección de 0,8 también acierta (respuesta: sube, y el recall llega a 1)
- [ ] Explico cómo una clase con AP50 de 1,000 puede tener omitidos

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Precisión y recall](02-precision-y-recall.md) | [Elegir el umbral](04-elegir-el-umbral.md) |
