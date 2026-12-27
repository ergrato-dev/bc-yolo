# Las tres partes de YOLO

> Una parte mira, otra combina y otra responde. Con eso se lee casi cualquier detector.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Nombrar las tres partes de un detector y decir qué hace cada una
- Seguir una foto desde los píxeles hasta las casillas
- Explicar por qué el cuello une mapas de distinto tamaño

## 1. El recorrido

![Backbone, cuello y cabeza con sus tamaños](../0-assets/01-tres-partes.svg)

Tu `yolo26n` tiene 24 capas, numeradas de 0 a 23:

| Parte | Capas | Qué hace | Parámetros |
|---|:--:|---|:--:|
| **Backbone** (columna vertebral) | 0 a 10 | Reduce la foto y aprende qué hay en ella | 53 % |
| **Cuello** (*neck*) | 11 a 22 | Combina lo aprendido a distintos tamaños | 35 % |
| **Cabeza** (*head*) | 23 | Da una clase y una caja por casilla | 12 % |

## 2. Backbone: qué hay

Es la CNN de la semana 04, más profunda. Cinco convoluciones con stride 2 reducen la foto cinco veces: 640, 320, 160, 80, 40
y 20. Mientras el tamaño baja, los canales suben de 3 a 256.

Es también la parte que más aprovecha el transfer learning: sus bordes y texturas sirven para cualquier objeto.

## 3. El problema que resuelve el cuello

Al final del backbone quedan dos clases de información en lugares distintos:

| Mapa | Sabe bien | Sabe mal |
|---|---|---|
| 80 × 80, al comienzo | **Dónde** está cada borde | Qué objeto es: ha visto poca foto |
| 20 × 20, al final | **Qué** objeto es: cada valor vio mucha foto | Dónde: una casilla cubre 32 píxeles |

Para detectar un objeto pequeño hacen falta las dos cosas. El cuello las junta en dos recorridos:

1. **De 20 a 80** (capas 11 a 16): agranda el mapa pequeño y lo pega al grande. El mapa fino aprende *qué*.
2. **De 80 a 20** (capas 17 a 22): vuelve a reducir y a pegar. El mapa grueso recupera *dónde*.

Dos operaciones sin parámetros lo hacen posible:

- **Upsample**: duplica el ancho y el alto repitiendo cada valor.
- **Concat**: pone un mapa detrás del otro. Si uno tiene 256 canales y el otro 128, salen 384. El tamaño debe ser igual, y por
  eso se agranda antes.

Verás en artículos los nombres **FPN** (*feature pyramid network*) para el primer recorrido y **PAN** (*path aggregation
network*) para los dos juntos.

## 4. Cabeza: la respuesta

Recibe tres mapas, de 80, 40 y 20 casillas por lado: las 8400 de la semana 04. Tiene dos ramas separadas:

- **Clase**: un número por cada clase.
- **Caja**: cuatro distancias desde el centro de la casilla hasta los bordes izquierdo, superior, derecho e inferior.

Están separadas porque piden cosas distintas: reconocer una taza depende de toda la taza; ajustar su caja, solo de los bordes.

YOLO26 tiene cada rama por duplicado: una pareja para la cabeza uno a muchos y otra para la cabeza uno a uno.

## 5. Para qué te sirve

- `freeze=10`, de la semana 06, congela las capas 0 a 9: casi todo el backbone.
- Los 12 grupos que no se copiaron al cambiar de clases están en la rama de clase de la cabeza.
- Si fallan los objetos pequeños, el mapa importante es el de 80 × 80. Bajar la foto a 320 lo deja en 40 × 40.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "El mapa de 20 × 20 es peor porque es pequeño" | Es el que más contexto tiene. Detecta los objetos grandes |
| "Cada mapa detecta una clase" | Todos los mapas detectan todas las clases. Cambia el tamaño del objeto |
| "Concat suma los mapas" | Los pone juntos. La convolución siguiente aprende a combinarlos |

## ✅ Comprueba que lo entendiste

- [ ] Digo qué parte falla si el modelo reconoce el objeto y ajusta mal la caja (respuesta: la rama de caja de la cabeza)
- [ ] Calculo los canales al concatenar 256 con 128 (respuesta: 384)
- [ ] Explico por qué hace falta agrandar antes de concatenar

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Semana 08 — Arquitectura de YOLO](../README.md) | [Los bloques](02-los-bloques.md) |
