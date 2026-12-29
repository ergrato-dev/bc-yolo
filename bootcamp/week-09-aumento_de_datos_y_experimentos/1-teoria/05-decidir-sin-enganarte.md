# Decidir sin engañarte

> La persona más fácil de engañar con tus resultados eres tú, porque quieres que salga bien.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Aplicar una regla de decisión escrita antes de ver las notas
- Calcular cuánta ventaja puede salir por azar
- Explicar por qué v2 no sale de la mejor semilla

## 1. Un resultado real

Tres experimentos, tres semillas, 50 dibujos, 50 épocas y entrada de 320. mAP50-95:

| Experimento | `hard`, media | Peor | Mejor | `v1`, media |
|---|:--:|:--:|:--:|:--:|
| `base` | 0,961 | 0,9363 | **0,9763** | 0,988 |
| `light` | **0,981** | **0,9755** | 0,9857 | 0,991 |
| `no_mosaic` | 0,924 | 0,8748 | 0,9505 | 0,992 |

![Las nueve notas en hard](../0-assets/03-semillas.svg)

`light` tiene mejor media, varía menos y no empeora en `v1`. ¿Ganó? Depende de la regla. Y la regla ya estaba escrita.

## 2. La regla

Una variante le gana a `base` si cumple las tres condiciones:

1. **No depende de la suerte**: su peor semilla supera a la mejor de `base`.
2. **Vale la pena**: su media gana al menos lo que pediste antes de entrenar.
3. **No rompe otra cosa**: en la carpeta de control no pierde esa misma cantidad.

`light` cumple la segunda y la tercera. Falla la primera: 0,9755 no supera 0,9763. Por ocho diezmilésimas, **no hay ganador**.

Dan ganas de cambiar la regla. Es el momento en que más cuidado hay que tener: si la mueves al ver las notas, siempre encontrarás una con
la que gana lo que querías.

## 3. Por qué una regla tan exigente

Supón que el cambio no sirve para nada, y que las seis notas de `base` y `light` son puro azar. ¿Con qué frecuencia quedarían las tres de
`light` por encima de las tres de `base`?

Hay 20 maneras de repartir seis notas en dos grupos de tres, y solo una pone las tres mejores en `light`: **1 de cada 20**. Con dos
semillas son 6 repartos: **1 de cada 6**. Una regla que falla una vez de cada seis no sirve para mucho.

Y el azar tiene otra oportunidad con cada variante que pruebas. Con diez variantes inútiles y tres semillas, es fácil que alguna "gane".
Por eso se prueban pocas y con una razón.

## 4. "No demostrado" no es "no sirve"

El resultado honesto de la tabla es: **`light` parece mejor en fotos oscuras y esta prueba no alcanza para afirmarlo**. Puedes:

- Quedarte con la referencia, que es lo que hace el programa.
- Diseñar otra prueba con más semillas, por ejemplo cinco nuevas para `base` y `light`, con la regla escrita antes.
- Conseguir fotos oscuras de verdad. Es lo que más información da.

`no_mosaic` deja otro aviso: en `v1` tiene la mejor media y en `hard`, la peor. Quien solo mire `v1` apagaría el mosaico sin ver el
riesgo con poca luz.

## 5. De dónde sale v2

Del experimento ganador, o de `base` si no ganó nadie, **con la primera semilla del plan**. No con la mejor.

La mejor nota de tres es, en parte, la más afortunada. Si la eliges, publicas una nota que no se repetirá. Con una semilla fijada de
antemano, la nota de v2 se parece a lo que puedes esperar.

## 6. Las fotos de val se gastan

Cada vez que eliges algo mirando val, te ajustas un poco a esas fotos. Después de muchos experimentos, tu nota en val es mejor que tu
sistema. Por eso existe test, y por eso **sigue cerrado hasta la semana 16**.

`hard` sale de las mismas fotos de val, oscurecidas. También se gasta.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "Perdió por 0,0008, la doy por buena" | La regla sirve porque no se negocia. Si te parece mala, cámbiala para la próxima prueba |
| "Si no hay ganador, perdí el tiempo" | Sabes cuánto varía tu referencia y qué idea merece otra prueba. Eso evita un cambio sin pruebas |
| "Miro test solo para desempatar" | Deja de ser una prueba con fotos nunca vistas |

## ✅ Comprueba que lo entendiste

- [ ] Digo qué condición falla `light` y cuáles cumple
- [ ] Explico de dónde sale 1 de cada 20
- [ ] Sé qué semilla usa v2 y por qué

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Tablas y SQL](04-tablas-y-sql.md) | [Práctica 01 — Ver los aumentos](../2-practicas/01-ver-los-aumentos.md) |
