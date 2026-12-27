# Los bloques

> La lista de capas asusta por los nombres. Son cuatro piezas, y tres están hechas con la primera.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Explicar el bloque `Conv`: convolución, normalización y activación
- Decir para qué sirven C3k2, SPPF y C2PSA sin memorizar su interior
- Calcular los parámetros de la primera capa

## 1. Conv, la pieza básica

En YOLO, `Conv` no es una convolución sola. Son tres pasos seguidos:

| Paso | Qué hace |
|---|---|
| Convolución | La de la semana 04, sin sesgo |
| **Normalización por lotes** (*batch normalization*) | Deja cada canal con media cercana a 0 y tamaño parecido, y después lo ajusta con dos números que aprende |
| **SiLU** | La activación. Se parece a ReLU, pero con una curva suave en lugar de una esquina |

**Por qué normalizar**: si los valores crecen o se apagan capa tras capa, el gradiente llega mal al comienzo. Normalizados, se
puede entrenar una red profunda con una tasa razonable.

La normalización se comporta distinto en cada modo. Al entrenar usa la media del lote; al detectar, la que fue guardando.
Por eso existen `model.train()` y `model.eval()`, y olvidar el segundo cambia los resultados.

La capa 0, con números: pasa de 3 a 16 canales con kernels de 3 × 3.

```text
convolución     3 x 16 x 3 x 3 = 432   (sin sesgo)
normalización   16 x 2         =  32   (dos números por canal)
total                            464
```

## 2. Los otros bloques

| Bloque | Idea | Dónde está |
|---|---|---|
| **C3k2** | Divide los canales en dos: una parte pasa por más convoluciones y la otra sigue directo. Al final se unen | Por toda la red |
| **SPPF** | Varios max pooling seguidos, sin reducir el tamaño. Cada casilla mira cada vez más lejos | Capa 9 |
| **C2PSA** | **Atención**: cada casilla compara su contenido con el de todas las demás y toma lo que le sirve | Capa 10 |

SPPF y C2PSA están al final del backbone, donde el mapa mide 20 × 20. La atención compara cada casilla con todas: 400 por 400
son 160 000 parejas. A 80 × 80 serían 41 millones.

## 3. El camino directo

C3k2 usa **conexiones residuales**: la salida de un bloque se **suma** a su entrada.

```text
salida = entrada + cambio(entrada)
```

El bloque solo aprende qué cambiar. Si no hay nada que cambiar, deja pasar la entrada. Además, la suma ofrece al gradiente un
camino corto hacia las primeras capas. Sin ese truco, las redes muy profundas entrenan peor que las cortas.

## 4. Fusionar para ir más rápido

Con el entrenamiento terminado, la normalización es una multiplicación y una suma con números fijos. Se pueden meter dentro
de los pesos de la convolución, sin cambiar el resultado. Se llama **fusionar** (*fuse*), y `predict` lo hace solo: `yolo26n`
baja de 2 572 280 a 2 408 932 parámetros. La cuenta también baja porque se retira la cabeza que no se usa.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| El mismo modelo da resultados distintos con la misma foto | Quedó en modo entrenamiento | `model.eval()` antes de detectar |
| Entrenar con lotes de 1 o 2 fotos sale mal | La media de tan pocas fotos no representa nada | Sube `batch`, aunque bajes `imgsz` |
| Dos programas dan una cantidad distinta de parámetros | Uno contó antes de fusionar | Compara siempre en el mismo punto |

## ✅ Comprueba que lo entendiste

- [ ] Calculo los parámetros de un `Conv` de 16 a 32 canales con kernel 3 (respuesta: 4608 + 64 = 4672)
- [ ] Explico por qué la atención va al final del backbone
- [ ] Digo qué hace `eval()` con la normalización

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Las tres partes de YOLO](01-las-tres-partes.md) | [Quién responde por cada objeto](03-quien-responde-por-cada-objeto.md) |
