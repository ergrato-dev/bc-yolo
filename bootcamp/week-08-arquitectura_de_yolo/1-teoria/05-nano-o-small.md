# Nano o small

> Más grande casi siempre acierta más y siempre cuesta más. La pregunta es si a ti te compensa.

**Tiempo estimado**: 20 min

## 🎯 Objetivos

- Explicar qué cambia entre los tamaños de una misma familia
- Diseñar una comparación justa entre dos modelos
- Decir cuándo una diferencia de notas no significa nada

## 1. La misma red, más ancha

YOLO26 viene en cinco tamaños: n, s, m, l y x. Todos tienen las mismas 24 capas y las mismas tres cuadrículas. Cambia cuántos canales
lleva cada capa y cuántas veces se repite cada bloque.

| | nano | small |
|---|:--:|:--:|
| Canales al final del backbone | 256 | 512 |
| Parámetros | 2,6 millones | 10,0 millones |
| Operaciones por foto de 640 | 6,1 GFLOPs | 22,8 GFLOPs |
| Archivo | 5,5 MB | 20,4 MB |

Un **GFLOP** son mil millones de operaciones con decimales. Sirve para comparar redes sin depender del equipo, pero no predice el tiempo:
también cuentan la memoria y cuánto se puede hacer a la vez. **La velocidad se mide**, como en la práctica 04.

## 2. Qué compras con más canales

Más canales son más patrones distintos en cada capa. Ayuda cuando el problema es difícil: muchas clases, clases parecidas u objetos
poco visibles.

No ayuda cuando el problema está en otro lado:

| Si el error es por... | Un modelo más grande... |
|---|---|
| Etiquetas equivocadas | Aprende mejor los errores |
| Situaciones que no están en train | Tampoco las ha visto |
| Objetos de pocos píxeles | Ayuda poco. Prueba primero con más resolución |
| Clases que se parecen, con buenas fotos | Suele ayudar |

Tu `error_report.md` de la semana 07 dice en qué fila estás.

## 3. Una comparación justa

Solo puede cambiar **una cosa**. Entre los dos entrenamientos deben ser iguales el dataset, con la misma huella, las épocas, la entrada,
el lote y la semilla. Al medir, las mismas fotos, los mismos costos y el mismo equipo.

El umbral es la excepción: cada modelo usa el suyo. La confianza de 0,4 en uno no significa lo mismo que en el otro.

## 4. La diferencia que no significa nada

La semilla decide el orden de las fotos y sus alteraciones. Con otra semilla, el mismo modelo saca otra nota. Resultado real con 50
dibujos, 50 épocas y entrada de 320, mAP50-95:

| Modelo | Semilla | `v1` | `hard` |
|---|:--:|:--:|:--:|
| nano | 0 | 0,989 | 0,976 |
| nano | 1 | 0,982 | 0,936 |
| small | 0 | 1,000 | **0,785** |
| small | 1 | 1,000 | **0,993** |

En las fotos difíciles, con la semilla 0 gana nano por mucho. Con la semilla 1 gana small. **Quien hizo un solo entrenamiento de cada
uno sacó una conclusión con toda seguridad, y otra persona, la contraria.**

La regla práctica: si repites con otra semilla y la nota se mueve tanto como la diferencia entre los modelos, no has demostrado cuál es
mejor. Con pocas fotos pasa mucho.

¿Y qué se hace entonces? Tres salidas honestas:

1. Repetir cada entrenamiento con dos o tres semillas y comparar los promedios. En la semana 09 lo organizas.
2. Conseguir más fotos en val, y que se parezcan a las condiciones difíciles.
3. Elegir el más rápido mientras no haya pruebas a favor del grande.

**Lo que no se hace** es probar semillas hasta que gane el que te gusta.

## 5. Decidir

1. Fija el tiempo máximo por foto que admite tu sistema.
2. Descarta los modelos que no lo cumplen.
3. Empieza por el más rápido de los que quedan.
4. Cambia a uno más lento solo si gana al menos lo que decidiste antes de medir.

Es la regla que programas en el proyecto.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "Uso el más grande que quepa" | Pagas ese costo en cada foto, para siempre |
| "Small da 0,62 y nano 0,61: gana small" | Con un entrenamiento de cada uno, eso puede ser azar |
| "Las notas en COCO dicen cuál me conviene" | Se midieron con otras fotos y 80 clases |

## ✅ Comprueba que lo entendiste

- [ ] Digo qué cambia entre nano y small, y qué no
- [ ] Nombro cinco cosas que deben ser iguales en una comparación justa
- [ ] Explico qué demuestra la tabla de la sección 4

---

| ← Anterior | Siguiente → |
|:---|---:|
| [La pérdida de un detector](04-la-perdida-de-un-detector.md) | [Práctica 01 — Recorrer la red](../2-practicas/01-recorrer-la-red.md) |
