# Active learning

> Tienes 30 fotos nuevas y tiempo para etiquetar 15. ¿Cuáles? Una forma de decidirlo es preguntarle a tu modelo.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Explicar el ciclo de active learning
- Calcular la duda de una foto a partir de sus confianzas
- Decir cuándo no le gana a elegir al azar

## 1. Etiquetar es lo caro

Tomar una foto cuesta segundos. Etiquetarla bien, un minuto o más. Por eso casi siempre sobran fotos y faltan etiquetas.

El **active learning** usa el modelo que ya tienes para elegir las fotos que más le enseñarían al siguiente:

![El ciclo: fotos sin etiquetar, elegir, etiquetar, entrenar y medir](../0-assets/02-ciclo.svg)

Si el modelo encuentra una taza con confianza 0,98, etiquetar esa foto le enseña poco. Si duda, le enseña más.

## 2. Medir la duda

Una detección con confianza 0,95 es casi segura. Una de 0,05 casi seguro no es nada. La duda máxima está en el centro:

```text
duda = 1 - |2 × confianza - 1|
```

| Confianza | 0,95 | 0,80 | 0,50 | 0,20 |
|---|:--:|:--:|:--:|:--:|
| Duda | 0,10 | 0,40 | 1,00 | 0,40 |

La duda de una **foto** es la de su detección más dudosa. Se ignoran las menores de 0,1, porque un detector siempre deja sospechas mínimas.

¿Y si el modelo no ve nada? Puede ser una foto vacía o un objeto que se le escapó entero. Desde fuera no se distinguen, así que
recibe duda 1. En la práctica 04 verás que las primeras elegidas de la prueba son justo las fotos sin objetos.

## 3. Dos frenos

Elegir solo por duda tiene dos problemas:

- **Repite.** Las diez más dudosas pueden ser la misma mesa oscura desde diez ángulos. Solución: un **tope por sesión**.
- **Tiene puntos ciegos.** Si el modelo confunde un tarro con una taza con confianza 0,97, no duda, y nunca elegirá esa foto. Solución:
  reservar algunas **al azar**.

En la prueba: 15 fotos, máximo 5 dudosas por sesión y 3 al azar.

## 4. ¿Le gana al azar?

Hay que medirlo, y lo hice. De las mismas 30 fotos nuevas, elegí 15 de dos formas y entrené tres semillas con cada una. mAP50-95 en `hard`:

| Train | Media | Peor | Mejor |
|---|:--:|:--:|:--:|
| v1, 50 fotos | 0,961 | 0,936 | 0,976 |
| v1 + 15 elegidas por duda | 0,992 | 0,988 | 1,000 |
| v1 + 15 elegidas al azar | 0,999 | 0,998 | 1,000 |

Las fotos nuevas mejoraron mucho. **Elegirlas por duda no aportó nada**: el azar quedó igual o mejor. Tiene explicación:

- Elegí la mitad. Con 15 de 30, las dos selecciones se parecen.
- Las tres sesiones ya apuntaban al problema, la poca luz. Lo importante fue **decidir qué fotos tomar**, no cuáles descartar.
- Tres de las elegidas por duda no tenían ningún objeto.

El active learning rinde cuando sobran fotos: miles de imágenes de una cámara y tiempo para cien. Con un conjunto pequeño, tómalo como
un orden para etiquetar, no como una ventaja asegurada.

## 5. Nunca en val

La selección por duda es solo para train. Un val elegido por el modelo tiene más fotos difíciles que la realidad, y su nota deja de decir cómo le va a tu
sistema.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "Las de menor confianza son las más útiles" | Una confianza de 0,02 no es duda: es casi seguro que no hay nada |
| "Descarto las vacías que eligió" | Etiquétalas sin cajas: enseñan qué es fondo |
| "Uso las cajas del modelo como etiquetas" | Le enseñas sus propios errores |

## ✅ Comprueba que lo entendiste

- [ ] Calculo la duda de 0,7 (respuesta: 0,6)
- [ ] Explico para qué sirven el tope por sesión y las fotos al azar
- [ ] Digo por qué en la prueba no le ganó al azar

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Vocabulario abierto](03-vocabulario-abierto.md) | [Versiones y comparaciones justas](05-versiones-y-comparaciones-justas.md) |
