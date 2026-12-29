# Aumento de datos

> Tienes pocas fotos. Puedes mostrarle a la red cada una de cien maneras distintas, si eliges bien cuáles.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Explicar qué aprende la red con una foto alterada
- Decir qué le pasa a la etiqueta en cada alteración
- Elegir y descartar aumentos según tu dominio

## 1. La misma foto, otra vez

El **aumento de datos** altera las fotos de train al azar, cada vez que la red las ve. En 100 épocas, la red no ve 100 veces la misma
foto: ve 100 versiones. Así le cuesta más memorizar y tiene que fijarse en lo que no cambia, que es el objeto.

No crea archivos nuevos ni cambia tu dataset. Tampoco se aplica a val: ahí mides con las fotos tal como son.

Lo usas desde la semana 06, con los valores que trae Ultralytics. Ahora los eliges tú:

| Opción | Valor | Qué hace |
|---|:--:|---|
| `hsv_h` | 0,015 | Cambia un poco el tono |
| `hsv_s` | 0,7 | Colores más vivos o más apagados |
| `hsv_v` | 0,4 | Brillo entre 0,6 y 1,4 veces el original |
| `degrees` | 0 | Gira la foto. Viene apagado |
| `translate` | 0,1 | Mueve la foto hasta un 10 % |
| `scale` | 0,5 | Aleja o acerca, entre 0,5 y 1,5 veces |
| `flipud` | 0 | Probabilidad de poner la foto cabeza abajo. Viene apagado |
| `fliplr` | 0,5 | Probabilidad de reflejarla como en un espejo |
| `mosaic` | 1,0 | Probabilidad de unir cuatro fotos en una |

**HSV** es otra forma de escribir un color: tono, saturación (qué tan vivo es) y valor (cuánta luz tiene). Separa la luz del color, y por
eso se puede oscurecer una foto sin teñirla.

## 2. La etiqueta se mueve con la foto

![Qué le pasa a la caja con luz, espejo y mosaico](../0-assets/01-aumentos.svg)

- **Luz y color**: nada se mueve. La caja queda igual.
- **Espejo**: el centro `cx` pasa a ser `1 - cx`. El tamaño no cambia.
- **Mosaico**: cada foto ocupa un cuarto. La caja mide la mitad y se mueve a su cuadrante.

Si la foto cambia y la caja no, le estás enseñando a la red que el objeto está donde no está. Ultralytics lo hace bien por ti. En la
práctica 01 lo programas para comprobar que lo entiendes.

## 3. Un aumento es una afirmación

Cada aumento le dice a la red: **"esto que cambio no importa"**. Solo sirve si en tu dominio es verdad.

| Aumento | Le dice que... | No lo uses si... |
|---|---|---|
| Espejo | Izquierda y derecha dan igual | Detectas flechas, texto o manos izquierda y derecha |
| Cabeza abajo | No hay arriba ni abajo | La cámara siempre está derecha |
| Tono | El color exacto no importa | El color distingue tus clases, como fruta verde y madura |
| Luz | Es el mismo objeto con sol o con sombra | Casi siempre sirve |
| Escala | Puede estar cerca o lejos | La cámara es fija y los objetos miden siempre lo mismo |

La pregunta útil es: **¿esa foto alterada podría llegarle a mi sistema?** Si nunca le llegará, gastas entrenamiento en un problema
que no tienes.

## 4. El mosaico

Une cuatro fotos en una. La red ve más objetos por imagen, más pequeños y sobre fondos mezclados. Ayuda mucho cuando hay pocas fotos.

Tiene un costo: ninguna foto real se ve así. Por eso Ultralytics lo apaga en las últimas 10 épocas, con `close_mosaic=10`, y las pérdidas
de train cambian de golpe en ese punto.

## 5. Lo que no arregla

El aumento varía lo que ya tienes. No inventa lo que falta. Si ninguna foto tiene una taza de metal, ningún cambio de luz crea una. Si
las etiquetas están mal, estarán mal en cada versión. Eso se corrige con datos, y es el tema de la semana 10.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "Más aumento siempre es mejor" | Si la foto deja de parecerse a las reales, la red aprende otro problema |
| "Aumento también val, para tener más fotos" | Ya no mides con fotos reales, y la nota deja de decir cómo le va a tu sistema |
| "Guardo las fotos alteradas en el dataset" | Pierdes variedad: serían siempre las mismas. Además pueden terminar en val |

## ✅ Comprueba que lo entendiste

- [ ] Calculo la caja `(0.3, 0.5, 0.2, 0.4)` después del espejo (respuesta: `(0.7, 0.5, 0.2, 0.4)`)
- [ ] Digo un aumento que mi dominio no admite, y por qué
- [ ] Explico por qué val no se aumenta

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Semana 09 — Aumento de datos, hiperparámetros y experimentos](../README.md) | [Hiperparámetros](02-hiperparametros.md) |
