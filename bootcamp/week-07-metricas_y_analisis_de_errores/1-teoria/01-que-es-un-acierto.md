# Qué es un acierto

> Antes de poner una nota hay que decidir, caja por caja, qué cuenta como acertar.

**Tiempo estimado**: 20 min

## 🎯 Objetivos

- Decidir si una detección es un acierto o un falso
- Emparejar detecciones y objetos sin contar dos veces
- Contar los omitidos

## 1. Tres resultados posibles

Comparas dos listas: los **objetos reales**, que son tus etiquetas, y las **detecciones** del modelo.

| Nombre | En inglés | Qué es |
|---|---|---|
| **Acierto** | *true positive*, TP | Una detección que corresponde a un objeto real |
| **Falso** | *false positive*, FP | Una detección que no corresponde a ninguno |
| **Omitido** | *false negative*, FN | Un objeto real que ninguna detección encontró |

Los usaste en la semana 01, contando a ojo. Ahora los cuenta un programa, y un programa necesita una regla exacta.

No existe el cuarto caso, "no había nada y no detectó nada": en una foto hay infinitos lugares vacíos y no se pueden
contar. Por eso en detección no se usa la **exactitud** de la semana 03.

## 2. La regla

Una detección es un acierto si cumple **las tres condiciones**:

1. Su clase es la del objeto.
2. Su IoU con el objeto es de 0,5 o más. El IoU de la semana 04 mide cuánto coinciden dos cajas.
3. Ese objeto no lo tomó antes otra detección.

![Cuatro detecciones y tres objetos](../0-assets/01-aciertos.svg)

## 3. Quién elige primero

Las detecciones eligen **de mayor a menor confianza**. Con el ejemplo de la figura:

| Turno | Detección | Confianza | Mejor IoU | Resultado |
|:--:|---|:--:|---|---|
| 1 | taza | 0,9 | 1,00 con la primera taza | Acierto |
| 2 | taza | 0,8 | 0,82 con la primera taza, que ya está tomada | **Falso** |
| 3 | cuaderno | 0,7 | 0,50 con el cuaderno | Acierto, por poco |
| 4 | taza | 0,6 | 0,25 con el cuaderno, que es de otra clase | **Falso** |

La segunda taza real no la encontró nadie: es un **omitido**. Total: 2 aciertos, 2 falsos y 1 omitido.

**¿Por qué una repetida es un falso?** Porque tu sistema contaría dos tazas donde hay una.

**Comprueba las cuentas**: aciertos más omitidos siempre da el número de objetos reales, y aciertos más falsos, el número de
detecciones. Aquí, 2 + 1 = 3 y 2 + 2 = 4.

## 4. La exigencia cambia el resultado

Si pides un IoU de 0,55, el cuaderno del turno 3 deja de ser un acierto. Pasa a ser **dos** errores: un falso, por la caja, y
un omitido, porque el objeto se queda sin pareja.

Por eso una nota sin su IoU no dice nada. De ahí viene el 50 de **mAP50**.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "La caja está casi encima, vale" | Sin un número, dos personas cuentan distinto |
| "Dos cajas sobre la misma taza son dos aciertos" | Hay un objeto: uno acierta y el otro es falso |
| "Confundir la clase es un solo error" | Son dos: un falso de una clase y un omitido de la otra |

## ✅ Comprueba que lo entendiste

- [ ] Hay 10 objetos, 8 detecciones y 6 aciertos: digo cuántos falsos y omitidos hay (respuesta: 2 y 4)
- [ ] Explico por qué el orden de confianza importa
- [ ] Sé por qué no se cuenta "no había nada y no detectó nada"

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Semana 07 — Métricas y análisis de errores](../README.md) | [Precisión y recall](02-precision-y-recall.md) |
