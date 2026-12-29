# Versiones y comparaciones justas

> Si cambias el examen al mismo tiempo que el alumno, la nota nueva no dice nada.

**Tiempo estimado**: 20 min

## 🎯 Objetivos

- Explicar qué puede cambiar entre v1 y v2 de un dataset, y qué no
- Evitar que las fotos nuevas contaminen val
- Leer una mejora sin exagerarla

## 1. Un dataset tiene versiones

`datasets/v1` no se toca nunca más. Las fotos nuevas van a `datasets/v2`, con su huella y su resumen en `dataset_v2.json`. Así puedes:

- Volver a entrenar cualquier modelo anterior con sus datos exactos.
- Decir de qué dataset salió cada nota.
- Comparar dos versiones, que es lo que haces esta semana.

## 2. Val se congela

![Las fotos nuevas entran solo a train; val y test son iguales en las dos versiones](../0-assets/03-versiones.svg)

Todas las fotos nuevas van a **train**. Val y test son idénticos en las dos versiones.

¿Por qué no volver a ejecutar `dataset.py` con todas las fotos? Porque reparte las sesiones otra vez. Una sesión que estaba en val pasaría a
train, y al revés. La nota de v2 saldría de otro examen, y no podrías compararla con ninguna de las que ya tienes.

## 3. La contaminación

Hay **contaminación** cuando algo de val se cuela en train. La nota sube y el sistema no mejora. Con fotos nuevas pasa de dos formas:

- **La sesión se repite.** Vuelves a `cocina_noche`, que está en val, y mandas esas fotos a train. La red aprende el examen.
- **Tomas las fotos mirando val.** Ves que falla con la taza roja de val, y fotografías esa misma taza roja. Corrige la **condición**,
  como poca luz, con otros objetos y otros lugares.

El programa del proyecto detecta la primera. La segunda depende de ti.

## 4. La comparación

Es un experimento como los de la semana 09, y usa las mismas herramientas. Lo único que cambia es `data`:

| Experimento | Dataset | Semillas | `hard`, media | Peor | Mejor | `v1`, media |
|---|:--:|:--:|:--:|:--:|:--:|:--:|
| `base` | v1 | 3 | 0,961 | 0,936 | 0,976 | 0,988 |
| `data_v2` | v2 | 3 | 0,992 | 0,988 | 1,000 | 0,995 |

Con la misma regla y una ganancia mínima de 0,02, `data_v2` cumple las tres condiciones: su peor semilla supera a la mejor de `base`, la
media sube 0,031 y en `v1` no baja.

En la semana 09, ningún cambio de opciones lo logró. Quince fotos bien elegidas, sí.

## 5. Lo que no puedes afirmar

- **Que mejora en todo.** Mejoró en `hard`, que son las fotos de val oscurecidas con un programa.
- **Que fue por la luz.** v2 también tiene más fotos, y con 50 épocas la red da más pasos: 5 por época en vez de 4. Para separar las causas harían
  falta más experimentos.
- **Que seguirá subiendo.** Con 1,000 en una semilla, `hard` ya no puede mostrar otra mejora. Cuando una medida llega al techo, necesitas
  fotos más difíciles.
- **Que en tu dominio pasará igual.** La prueba usa dibujos. Tus números serán otros, y pueden no mejorar.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "Agrego también fotos a val, para medir mejor" | Es otra medida. Si la necesitas, crea una carpeta aparte, como `hard` |
| "Corrijo una etiqueta de v1 y sigo" | La huella cambia y `train.py` lo rechaza. Es una versión nueva |
| "No mejoró, borro v2" | Un resultado negativo también se guarda: evita repetir el intento |

## ✅ Comprueba que lo entendiste

- [ ] Explico por qué las fotos nuevas no se reparten entre train, val y test
- [ ] Doy un ejemplo de contaminación en mi dominio
- [ ] Digo dos cosas que una mejora en `hard` no demuestra

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Active learning](04-active-learning.md) | [Práctica 01 — Radiografía del dataset](../2-practicas/01-radiografia-del-dataset.md) |
