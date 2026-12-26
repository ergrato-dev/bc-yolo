# Precisión y recall

> Dos preguntas distintas: ¿le creo cuando avisa? y ¿encuentra todo lo que hay?

**Tiempo estimado**: 20 min

## 🎯 Objetivos

- Calcular precisión y recall a partir de tres conteos
- Explicar por qué casi siempre una sube cuando la otra baja
- Saber qué oculta el F1

## 1. Dos divisiones

La **precisión** (*precision*) es la parte de las detecciones que son ciertas:

```text
precisión = aciertos / (aciertos + falsos)
```

El **recall**, o exhaustividad, es la parte de los objetos reales que se encontraron:

```text
recall = aciertos / (aciertos + omitidos)
```

Con el ejemplo de la teoría 01, 2 aciertos, 2 falsos y 1 omitido:

- Precisión: 2 / 4 = 0,50. La mitad de los avisos son ciertos.
- Recall: 2 / 3 = 0,67. Encontró dos de cada tres objetos.

**Para recordarlo**: la precisión divide entre lo que **dijo** el modelo; el recall, entre lo que **había**.

## 2. Cada una se puede engañar

| Modelo | Precisión | Recall | ¿Sirve? |
|---|:--:|:--:|---|
| Avisa una sola vez, y acierta | 1,00 | Casi 0 | No: se pierde casi todo |
| Llena la foto de cajas | Casi 0 | Cerca de 1 | No: nadie le cree |

Por eso se informan siempre **juntas**.

## 3. El umbral mueve las dos

![Precisión y recall según el umbral](../0-assets/03-umbral.svg)

Son datos reales: el modelo de prueba sobre fotos oscuras y borrosas. Al subir el umbral de confianza:

- Quedan menos detecciones, y las que quedan son más seguras. **La precisión tiende a subir.**
- Se pierden objetos. **El recall baja** o se queda igual; nunca sube.

En la figura la precisión llega a 1,00 con umbral 0,60, pero el recall es de 0,24: tres de cada cuatro objetos se pierden.

## 4. El F1

El **F1** resume las dos en un número entre 0 y 1:

```text
F1 = 2 × precisión × recall / (precisión + recall)
```

Castiga el desequilibrio. Con precisión 1,00 y recall 0,24, el promedio común daría 0,62; el F1 da 0,39.

**Qué oculta**: supone que un falso y un omitido cuestan lo mismo. En casi ningún problema real es así. La teoría 04
propone algo mejor.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "Precisión 0,95: es un gran modelo" | Falta el recall |
| "Son la precisión y el recall del modelo" | Son los de un modelo **con un umbral**. Cambia el umbral y cambian |
| "La precisión es la exactitud" | La exactitud cuenta también los casos negativos, que aquí no existen |

## ✅ Comprueba que lo entendiste

- [ ] Con 30 aciertos, 10 falsos y 20 omitidos, calculo las dos (respuesta: 0,75 y 0,60)
- [ ] Digo cuál empeora si bajo el umbral, y por qué
- [ ] Explico qué supone el F1 sobre los costos

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Qué es un acierto](01-que-es-un-acierto.md) | [La curva y el AP](03-la-curva-y-el-ap.md) |
