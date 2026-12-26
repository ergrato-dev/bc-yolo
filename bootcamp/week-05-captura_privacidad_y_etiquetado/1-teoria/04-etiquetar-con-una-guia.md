# Etiquetar con una guía

> Si dibujas la taza con asa el lunes y sin asa el martes, el modelo no sabe a quién creerle.

**Tiempo estimado**: 30 min

## 🎯 Objetivos

- Dibujar cajas ajustadas y consistentes
- Escribir reglas para los casos dudosos
- Medir si dos etiquetados coinciden

## 1. Una caja ajustada

La caja toca los cuatro bordes del objeto: ni aire alrededor ni partes cortadas.

![Caja ajustada, floja, cortada y de un objeto tapado](../0-assets/03-cajas.svg)

**Etiqueta todos los objetos de tus clases en cada foto.** Lo que no tiene caja se enseña como fondo. Una taza
olvidada le dice al modelo: "esto no es una taza".

## 2. Los casos dudosos

Un objeto **ocluido** está tapado en parte por otro. Uno **truncado** está cortado por el borde de la foto. No hay una
única respuesta correcta para ellos. Lo que importa es decidir una vez y cumplirlo siempre:

| Caso | Regla recomendada para empezar |
|---|---|
| Objeto tapado en parte | Se etiqueta lo que se ve, si se ve al menos una cuarta parte |
| Objeto cortado por el borde | Igual: solo lo que se ve |
| Muy lejos o borroso | Se etiqueta si tú lo reconoces sin mirar las otras fotos |
| Dibujo o foto del objeto | No se etiqueta |
| Pila de objetos iguales | Una caja por objeto que se distinga, nunca una caja para el grupo |
| Reflejo | No se etiqueta |

## 3. La guía de etiquetado

Es un documento corto que permite a otra persona etiquetar igual que tú. Dice, para cada clase, **qué es, qué no
es y qué entra en la caja**:

> **taza**: recipiente con asa para beber. Un vaso sin asa no es una taza. La caja incluye el asa y excluye el plato.

La primera versión nunca está completa. Etiquetas unas pocas fotos, aparece un caso que no previste y agregas la
regla. Por eso empiezas con un **piloto** de 16 fotos y no con las 80.

## 4. Medir la consistencia

Etiquetas dos veces las mismas fotos sin mirar la primera vez, o le pides a otra persona que lo haga con tu guía.
Después comparas:

1. Cada caja se empareja con la de la misma clase que más se le parece, según el **IoU** de la semana 04.
2. Las que quedan sin pareja son desacuerdos: alguien vio un objeto, o una clase, que el otro no.
3. El **IoU medio** de las parejas dice cuánto se parecen los bordes.

| Resultado | Qué significa | Qué cambias |
|---|---|---|
| Cajas sin pareja | No está claro qué se etiqueta | La definición de la clase o el caso dudoso |
| IoU medio menor que 0,8 | No está claro dónde termina el objeto | Qué entra en la caja |
| Sin cajas sueltas e IoU de 0,8 o más | La guía funciona | Nada: etiqueta el resto |

El 0,8 es un punto de partida, no una ley. En objetos pequeños, unos pocos píxeles bajan mucho el IoU: dos cajas
de 10 × 10 corridas 1 píxel en cada dirección comparten 9 × 9 = 81 de 119, un IoU de 0,68.

Este número también es un techo. Si tú mismo coincides contigo en 0,85, no tiene sentido exigirle 0,95 al modelo.

## 🧯 Errores comunes

| Error | Consecuencia | Qué hacer |
|---|---|---|
| Etiquetar solo el objeto principal | Los demás se aprenden como fondo | Todos los objetos, siempre |
| Cambiar una regla a la mitad | Dos criterios en el mismo dataset | Corrige las fotos anteriores |
| Repetir el etiquetado mirando el primero | Un acuerdo falso | Espera unas horas y no abras el piloto |

## ✅ Comprueba que lo entendiste

- [ ] Escribo qué es y qué no es cada una de mis clases
- [ ] Decido qué hago con una taza tapada a la mitad
- [ ] Explico qué indica una caja sin pareja

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Docker en lo esencial](03-docker-en-lo-esencial.md) | [Formato YOLO y particiones](05-formato-yolo-y-particiones.md) |
