# Partir de lo aprendido

> Un modelo que ya distingue bordes, texturas y formas no tiene que volver a aprenderlos para reconocer tus objetos.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Explicar qué es el transfer learning y por qué necesita menos fotos
- Decir qué parte de la red se conserva y cuál se reemplaza
- Elegir entre ajustar todo, congelar una parte o empezar de cero

## 1. Qué se transfiere

En la semana 04 viste que las primeras capas de una CNN encuentran bordes y manchas, y que las siguientes los combinan en
formas. Un borde es un borde en una taza, en un perro o en un extintor. Por eso esos pesos sirven para clases que el
modelo nunca vio.

**Transfer learning** (*aprendizaje por transferencia*) es empezar el entrenamiento con los pesos de otro modelo, en lugar
de números al azar. Seguir ajustándolos con tus fotos se llama **ajuste fino** (*fine-tuning*). Tu punto de partida es
`yolo26n.pt`, entrenado con las 80 clases de COCO.

## 2. Qué se conserva y qué cambia

![Capas que se conservan y capa que se reemplaza](../0-assets/01-transferencia.svg)

Al empezar, Ultralytics escribe una línea como esta:

```text
Transferred 696/708 items from pretrained weights
```

El modelo guarda sus números en 708 grupos. Coinciden 696 y se copian. Los otros 12 están en la última parte, la que
da una confianza por clase: antes eran 80 clases y ahora son 3, así que el tamaño ya no encaja y esos números
empiezan de nuevo.

Es normal que no sean todos. Si dice `0/708`, o la línea no aparece, estás entrenando desde cero.

## 3. Tres formas de empezar

| Forma | Qué se ajusta | Cuándo conviene |
|---|---|---|
| **Ajuste completo** | Los 2,5 millones de parámetros | Casi siempre. Es lo que usas en el proyecto |
| **Capas congeladas** (*freeze*) | Solo las que no están congeladas | Muy pocas fotos, o poca potencia |
| **Desde cero** | Todo, desde números al azar | Cientos de miles de fotos, o imágenes que no se parecen a fotos |

**Congelar** una capa es impedir que sus pesos cambien. Con `freeze=10` quedan fijas las 10 primeras de las 24 capas de
`yolo26n`: 1,1 de sus 2,5 millones de parámetros.

## 4. Cuánto se nota

Resultado real con 50 dibujos de entrenamiento, 30 épocas y el mismo reparto. La nota va de 0 a 1 y se explica en la
teoría siguiente:

| Forma | Mejor nota en val |
|---|:--:|
| Ajuste completo | 0,915 |
| Con 10 capas congeladas | 0,912 |
| Desde cero | 0,002 |

Desde cero no aprendió casi nada: 50 imágenes no alcanzan para descubrir qué es un borde. Congelar no perjudicó, porque
las primeras capas ya servían. Son dibujos sencillos: con tus fotos la nota será más baja, pero el orden suele
repetirse. Lo compruebas en la práctica 02.

## 5. Lo que también se hereda

- **La licencia**: un modelo ajustado a partir de `yolo26n.pt` sigue siendo una obra derivada. Vale lo que decidiste en
  la semana 01 sobre AGPL-3.0.
- **Los sesgos**: COCO tiene sobre todo fotos de ciertos países y situaciones. Lo que allí no aparece se aprende solo
  de tus fotos.
- **El olvido**: el modelo ajustado detecta **tus** clases y ya no las 80 de antes. Si también necesitas personas, debes
  etiquetarlas o usar los dos modelos.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "Mi clase no está en COCO, no puedo aprovecharlo" | Se transfieren bordes y formas, no nombres |
| "Con transfer learning da igual tener pocas fotos" | Necesitas menos, pero la variedad sigue mandando |
| "Congelar siempre es mejor con pocas fotos" | Se mide. Si tus imágenes se parecen poco a COCO, congelar estorba |

## ✅ Comprueba que lo entendiste

- [ ] Explico por qué 12 grupos no se copiaron
- [ ] Digo qué forma de empezar uso en el proyecto y por qué
- [ ] Sé qué deja de detectar el modelo después de ajustarlo

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Semana 06 — Transfer learning y primer entrenamiento](../README.md) | [El entrenamiento de un detector](02-el-entrenamiento-de-un-detector.md) |
