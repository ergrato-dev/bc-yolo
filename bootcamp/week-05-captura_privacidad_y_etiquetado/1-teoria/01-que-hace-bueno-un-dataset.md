# Qué hace bueno un dataset

> El modelo solo aprende lo que hay en tus fotos. Esta semana decides qué va a saber.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Planear sesiones de fotos variadas
- Decidir cuántas fotos tomar y por qué
- Usar fotos sin objetos para reducir falsas alarmas

## 1. Dataset, foto y sesión

Un **dataset** es un conjunto de datos preparado para entrenar. Para detectar objetos, cada foto lleva sus
**etiquetas** (*labels*): qué objetos hay y en qué caja está cada uno.

Una **sesión** es una tanda de fotos tomadas en el mismo lugar y momento. Las fotos de una sesión se parecen:
misma mesa, misma luz. Por eso, diez fotos de una sesión enseñan menos que diez fotos de cinco sesiones.

## 2. Variedad antes que cantidad

El modelo busca la pista más fácil. Si todas tus tazas están sobre madera, puede aprender "madera" y fallar en
una mesa blanca. Varía a propósito lo que cambiará en el uso real:

| Qué varía | Ejemplo |
|---|---|
| Lugar y fondo | Mesa, piso, estante |
| Luz | Ventana de día, bombillo de noche, contraluz |
| Distancia y ángulo | De cerca, desde arriba, desde el otro lado del cuarto |
| Ejemplar | Tres tazas distintas, no una sola |
| Compañía | Solo, en grupo, tapado en parte |

Toma las fotos **con la cámara y desde el lugar en que se usará el sistema**, siempre que puedas.

## 3. Cuántas fotos

Para un sistema serio, Ultralytics recomienda 1500 fotos o más por clase. En 10 horas no es posible y tampoco
hace falta para aprender. Tu versión 1 tiene:

- **80 fotos** en **8 sesiones** de unas 10 fotos
- **20 objetos etiquetados por clase**, como mínimo

En la semana 06 no entrenas desde cero: partes de un modelo que ya sabe ver, y por eso 80 fotos alcanzan para
una primera versión. En la semana 07 mides en qué falla y en la 10 agregas las fotos que faltan. **Un dataset
pequeño, variado y bien etiquetado sirve más que uno grande y descuidado.**

## 4. Fotos sin objetos

Una foto de fondo (*background*) no contiene ninguna de tus clases. Enseña a **no** detectar: una mesa vacía,
un plato que parece taza. Incluye cerca de un 10 %: una por sesión.

## 5. Clases equilibradas

Si tienes 200 tazas y 10 cintas métricas, el modelo ve pocas veces la cinta y la aprende peor. No hace falta que
las cantidades sean iguales. Evita que una clase tenga muchas veces más objetos que otra.

## 🧯 Errores comunes

| Error | Consecuencia | Qué hacer |
|---|---|---|
| 80 fotos en la misma mesa | Falla en cualquier otra | Ocho sesiones distintas |
| Solo fotos perfectas | Falla con poca luz o de lejos | Incluye las difíciles que ocurren de verdad |
| Descargar fotos de catálogo | Fondo blanco que no existe en tu dominio | Toma las tuyas |

## ✅ Comprueba que lo entendiste

- [ ] Nombro ocho sesiones posibles para mi dominio
- [ ] Explico por qué una foto sin objetos ayuda
- [ ] Sé qué clase de mi ficha será más difícil de conseguir

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Semana 05 — Captura, privacidad y etiquetado](../README.md) | [Privacidad de las fotos](02-privacidad-de-las-fotos.md) |
