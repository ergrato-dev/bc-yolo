# Vocabulario abierto

> Un detector al que le escribes lo que buscas. Parece que ya no necesitas entrenar. Mídelo antes de creerlo.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Explicar cómo un modelo detecta una clase con la que no fue entrenado
- Escribir y comparar frases de búsqueda
- Decidir para qué usarlo en tu proyecto

## 1. Clases fijas y clases escritas

Tu modelo tiene **vocabulario cerrado**: detecta las clases de tu dataset y ninguna más. Para agregar una, etiquetas y entrenas.

Uno de **vocabulario abierto** recibe las clases como texto en el momento de usarlo. Le escribes `white cup` y busca tazas blancas.

## 2. Cómo es posible

Se entrena con millones de imágenes acompañadas de texto, y aprende a convertir las dos cosas en listas de números comparables:

1. Un **codificador de texto** convierte `white cup` en una lista de números, llamada **embedding**.
2. La red convierte cada zona de la foto en otra lista del mismo largo.
3. Si las dos listas se parecen, esa zona es una `white cup`.

En la capa final de tu modelo hay una columna por clase, aprendida con tus fotos. Aquí esa columna la escribe el codificador de texto.

Usas **YOLOE**, que viene en Ultralytics. YOLO-World y Grounding DINO siguen la misma idea.

## 3. Las palabras importan

Estos son resultados reales, en las 20 fotos de val de la prueba. Son dibujos: rectángulos de colores con algún detalle.

| Frases | Confianza mínima | Cintas (16) | Cuadernos (7) | Tazas (14) |
|---|:--:|:--:|:--:|:--:|
| `tape measure`, `notebook`, `mug` | 0,25 | 0 | 0 | 0 |
| `yellow box`, `blue book`, `white cup` | 0,25 | 4 | 0 | 0 |
| `yellow box`, `blue book`, `white cup` | 0,05 | 14 | 0 | 0 |

El modelo aprendió de fotos, y mis cintas dibujadas no parecen cintas: parecen cajas amarillas. Con esa frase las encuentra. Los cuadernos y las
tazas, con ninguna de las que probé.

Con fotos reales de objetos comunes suele ir mejor, pero no lo des por hecho: **mide en tu val**. Tres consejos:

- Escribe en inglés: la mayoría de sus textos lo están.
- Describe lo que se ve, como color y forma, no para qué sirve.
- La confianza no se compara con la de tu modelo. Busca su propio umbral.

## 4. Para qué te sirve

| Uso | ¿Conviene? |
|---|---|
| Ver si una idea es viable antes de etiquetar | Sí. Tardas minutos |
| Proponer cajas que una persona corrige | Sí, si en val acierta la mayoría |
| Etiquetar solo, sin revisión | No. Sus errores pasan a ser tu verdad |
| Reemplazar tu modelo en producción | Rara vez: el tuyo es más pequeño y conoce tu dominio |

Las cajas propuestas se llaman **preetiquetas**. Tienen un riesgo: quien corrige tiende a aceptar lo que ya está dibujado. Una caja floja que
borrarías si la hubieras hecho tú se queda. Mide también el tiempo: con 15 fotos, dibujar desde cero es igual de rápido.

## 5. Licencias

Antes de usar un modelo ajeno, lee **dos** licencias: la del código y la de los pesos. No siempre coinciden. YOLOE en Ultralytics es AGPL-3.0, como lo
que ya usas. El codificador de texto MobileCLIP2 es de Apple y sus pesos tienen licencia propia, en el archivo `LICENSE_MODELS` de su
[repositorio](https://github.com/apple/ml-mobileclip). Léela antes de usarlo fuera del bootcamp.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "No encontró nada, no funciona" | Prueba otra frase y otro umbral antes de concluir |
| "Encontró 14 de 16, ya no etiqueto" | Falta saber qué hace con las otras clases y con tus fotos difíciles |
| "Ajusto la frase hasta que val salga perfecta" | También así se gasta val. Prueba pocas frases y anótalas todas |

## ✅ Comprueba que lo entendiste

- [ ] Explico de dónde salen los números de una clase en mi modelo y en YOLOE
- [ ] Escribo dos frases distintas para una de mis clases
- [ ] Digo por qué una preetiqueta necesita revisión

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Objetos pequeños](02-objetos-pequenos.md) | [Active learning](04-active-learning.md) |
