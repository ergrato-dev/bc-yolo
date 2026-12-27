# Quién responde por cada objeto

> Hay 8400 casillas y 3 objetos. Antes de corregir a la red hay que decidir a quién corregir.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Explicar qué es la asignación y por qué hace falta
- Asignar casillas a mano en una cuadrícula de 4 × 4
- Distinguir una asignación fija de la que usa YOLO

## 1. La pregunta

Tu etiqueta dice "hay una taza en esta caja". No dice qué casilla debe encontrarla. La **asignación** (*label assignment*)
reparte los papeles en cada paso del entrenamiento:

- **Casilla positiva**: responde por un objeto. Debe decir su clase y ajustar su caja.
- **Casilla de fondo**: debe decir "nada". Su caja no se corrige, porque no hay con qué compararla.

Solo existe durante el entrenamiento. Al detectar, cada casilla responde por su cuenta.

## 2. Un ejemplo en papel

![Asignación de dos objetos en una cuadrícula de 4 por 4](../0-assets/02-asignacion.svg)

Imagen de 32 × 32, stride 8: hay 16 casillas, con centros en 4, 12, 20 y 28. La regla sencilla es:

1. Son candidatas las casillas cuyo **centro** cae dentro de la caja.
2. Si hay más de 9, quedan las 9 más cercanas al centro del objeto.
3. Si dos objetos quieren la misma casilla, se la queda el **más pequeño**: tiene menos opciones.

| Objeto | Caja | Casillas que contiene | Casillas que recibe |
|---|---|:--:|:--:|
| 0, grande | 0, 0, 24, 24 | 9 | 8 |
| 1, pequeño | 16, 16, 32, 32 | 4 | 4 |

La casilla con centro en (20, 20) está en las dos cajas y la recibe el pequeño. Las otras 4 son fondo.

## 3. Cuando nadie responde

Una caja de 5, 5 a 11, 11 cabe entre los centros 4 y 12. **No contiene ninguno**, así que ninguna casilla responde por ella y
la red nunca aprende ese objeto, aunque la etiqueta sea perfecta.

YOLO se protege agrandando las cajas muy pequeñas solo para elegir candidatas. Aun así, un objeto de pocos píxeles recibe
pocas casillas. Es una razón más para no reducir la foto si tus objetos son pequeños.

## 4. La asignación de YOLO

La regla anterior es fija: mira la posición y no lo que la red sabe. YOLO usa **TAL** (*task-aligned learning*). Entre las
casillas de adentro, elige las que ya lo hacen mejor en las dos tareas:

```text
puntaje = confianza^0,5 x IoU^6
```

El exponente 6 castiga mucho una caja floja: con IoU de 0,9 queda 0,53; con 0,5, queda 0,016. Así se premia a la casilla que
acierta la clase **y** ajusta la caja, y la confianza termina diciendo algo sobre la calidad de la caja.

Las dos cabezas de YOLO26 se diferencian justo aquí:

| Cabeza | Casillas por objeto | Consecuencia |
|---|:--:|---|
| Uno a muchos | Hasta 10 | Aprende con más ejemplos. Hay repetidas y necesita NMS |
| Uno a uno | 1 | No hay repetidas. Aprende con menos ejemplos |

Por eso se entrenan juntas: la primera enseña más rápido al backbone que las dos comparten.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "La casilla debe ver el objeto entero" | Basta que su centro caiga adentro. El campo receptivo ve mucho más que la casilla |
| "Cuantas más casillas positivas, mejor" | Las del borde ven sobre todo fondo y aprenden mal |
| "La asignación también corre al detectar" | Usa las etiquetas. En una foto nueva no hay |

## ✅ Comprueba que lo entendiste

- [ ] Repito la asignación del ejemplo sin mirar
- [ ] Digo qué pasa con una caja que no contiene ningún centro
- [ ] Explico por qué la cabeza uno a uno no necesita NMS

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Los bloques](02-los-bloques.md) | [La pérdida de un detector](04-la-perdida-de-un-detector.md) |
