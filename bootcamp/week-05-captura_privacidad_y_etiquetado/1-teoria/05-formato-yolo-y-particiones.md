# Formato YOLO y particiones

> Las etiquetas ya existen. Falta ponerlas donde YOLO las busca y separar un examen que nadie haya visto.

**Tiempo estimado**: 30 min

## 🎯 Objetivos

- Leer un archivo de etiquetas de YOLO
- Separar train, val y test sin fuga de datos
- Explicar para qué sirve la huella de un dataset

## 1. Un archivo de texto por foto

`cocina_dia__03.txt` describe a `cocina_dia__03.jpg`, con una línea por objeto:

```text
2 0.137500 0.324000 0.180000 0.216000
0 0.415000 0.448000 0.130000 0.087000
```

Cada línea es `clase cx cy ancho alto`: el formato de la semana 02, con valores entre 0 y 1. Una foto sin objetos
tiene un archivo **vacío**.

La clase es un número, y el número solo significa algo junto a la lista de nombres. Si una herramienta ordena
"cuaderno, taza" y otra "taza, cuaderno", todas tus tazas pasan a ser cuadernos **sin que ningún programa dé error**.
Por eso tu código traduce el número a nombre al leer, y el nombre a número al escribir.

## 2. Las carpetas y data.yaml

```text
datasets/v1/
├── data.yaml
├── images/{train,val,test}/   fotos
└── labels/{train,val,test}/   un .txt por foto, con el mismo nombre
```

Ultralytics cambia `images` por `labels` en la ruta de cada foto para encontrar su etiqueta. `data.yaml` le dice
dónde está cada parte y cómo se llama cada clase:

```yaml
train: images/train
val: images/val
test: images/test
names:
  0: "cinta métrica"
  1: "cuaderno"
  2: "taza"
```

## 3. Tres partes, tres usos

| Parte | Para qué | Cuándo se mira | En tu v1 |
|---|---|---|:--:|
| **train** | Ajustar los pesos | En cada época | 70 % |
| **val** | Elegir época, tasa y umbral | Durante todo el trabajo | 20 % |
| **test** | Saber cuánto vale el resultado final | **Una vez, al final** | 10 % |

Cada vez que decides algo mirando un número, ese número deja de ser imparcial. Por eso test queda guardado.

## 4. Se reparten sesiones, no fotos

![Reparto por foto y reparto por sesión](../0-assets/04-particiones.svg)

Las fotos de una sesión son casi copias. Si unas van a train y otras a val, el modelo reconoce la mesa y la nota
sale alta: es la **fuga de datos** de la semana 03. Cada sesión va **completa** a una sola parte.

Las sesiones se mezclan con una **semilla**, un número que fija el orden "al azar": con la misma semilla obtienes el
mismo reparto. Como las sesiones no se parten, los porcentajes son aproximados.

Cambiar la semilla porque a test le falta una clase es válido. Cambiarla hasta que la nota del modelo suba es hacer
trampa.

## 5. Versión y huella

Las fotos no van a git. ¿Cómo sabes dentro de un mes con qué datos entrenaste? Con un resumen que sí va a git: la
semilla, qué sesión fue a cada parte, las cantidades y una **huella SHA-256** de todos los archivos. Si cambia una
sola caja, cambia la huella.

**Un dataset publicado no se corrige: se crea el siguiente.** Los cambios de la semana 10 forman la versión `v2`.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| El modelo confunde clases de forma sistemática | El orden de `names` no es el de las etiquetas | Traduce por nombre, no por número |
| Ultralytics informa muchas fotos `backgrounds` | No encuentra los `.txt` | Mismo nombre y carpeta `labels` paralela a `images` |
| Nota altísima en val y mala en la calle | Una sesión quedó en dos partes | Reparte sesiones completas |

## ✅ Comprueba que lo entendiste

- [ ] Leo la primera línea del ejemplo y digo qué objeto es y si está a la izquierda o a la derecha (respuesta:
  taza, a la izquierda)
- [ ] Explico por qué una sesión no se reparte
- [ ] Sé cuándo puedo mirar test

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Etiquetar con una guía](04-etiquetar-con-una-guia.md) | [Práctica 01 — Capturar y limpiar](../2-practicas/01-capturar-y-limpiar.md) |
