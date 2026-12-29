# Qué le falta al dataset

> Llevas dos semanas cambiando el modelo con las mismas 50 fotos. Ahora cambias las fotos.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Relacionar cada tipo de error con lo que falta en los datos
- Reconocer un desbalance que importa y uno que no
- Decidir qué fotos salir a tomar

## 1. Del error a la foto que falta

En la semana 07 clasificaste los errores. Cada tipo apunta a un problema distinto de los datos:

| Error | Causa probable | Qué haces |
|---|---|---|
| Omitido, siempre con poca luz | Train casi no tiene fotos así | Tomar fotos en esa condición |
| Omitido, siempre objetos lejanos | El objeto llega a la red con muy pocos píxeles | Entrada más grande o recortes ([teoría 02](02-objetos-pequenos.md)) |
| Clase confundida | Se parecen y hay pocos ejemplos que las distingan | Fotos con las dos juntas, y revisar la guía de etiquetado |
| Falso en el fondo | La red nunca vio ese fondo vacío | Fotos **sin objetos** de ese lugar |
| Ubicación floja | Cajas dibujadas con criterios distintos | Corregir etiquetas, no agregar fotos |

Agregar fotos al azar corrige poco: la mayoría se parece a las que ya tienes.

## 2. El desbalance

Hay **desbalance de clases** cuando una clase tiene muchos más ejemplos que otra. La red se equivoca menos si apuesta por la frecuente,
así que la escasa sale perdiendo.

Se cuentan **cajas**, no fotos: una foto con ocho cuadernos son ocho ejemplos de cuaderno. Y se cuentan en **train**, que es donde se
aprende.

Este es el dataset de la prueba, hecho con dibujos:

| Clase | Cajas en train | Parte |
|---|:--:|:--:|
| cinta métrica | 27 | 29 % |
| cuaderno | 32 | 35 % |
| taza | 33 | 36 % |

No es un problema. No existe un número mágico, pero mira con cuidado cuando una clase tenga la mitad de cajas que otra, **y** además su AP sea
menor. Si la escasa ya sale bien, deja las cosas como están.

También hay desbalances que no aparecen en esa tabla: 45 fotos de día y 5 de noche, o todas las tazas en la misma cocina. Esos los
encuentras mirando sesiones, no clases.

## 3. Cómo se corrige

En orden, de lo que más ayuda a lo que menos:

1. **Conseguir ejemplos nuevos** de lo que falta, con otros objetos y otros lugares.
2. **Repetir** en train las fotos de la clase escasa. No agrega información: la red ve más veces lo mismo y puede memorizarlo.
3. **Quitar** fotos de la clase abundante. Pierdes datos. Con un dataset pequeño, no lo hagas.

Val no se equilibra. Val representa lo que tu sistema va a encontrar, y si allí las cintas son escasas, así debe quedar.

## 4. Las fotos sin objetos también enseñan

Una foto del mostrador vacío, etiquetada sin ninguna caja, le dice a la red "aquí no hay nada". Sirve contra los falsos en el fondo. En la prueba,
5 de las 50 fotos de train están vacías. Con pocas basta: si son la mayoría, la red aprende a callarse.

## 5. Más fotos no siempre

Antes de salir con la cámara, descarta lo barato:

- ¿Las etiquetas de los errores están bien? Una caja mal puesta en val cuenta como error del modelo sin serlo.
- ¿El objeto se ve en la foto? Si tú no lo reconoces, la red tampoco.
- ¿Esa condición va a ocurrir? Si tu sistema nunca trabaja de noche, no gastes tiempo en fotos nocturnas.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "Tomo 200 fotos más en la misma mesa" | Son casi la misma foto. Vale más una sesión nueva de 10 |
| "Pongo las fotos difíciles en val" | Si val cambia, no puedes comparar con las notas anteriores |
| "Busco que todas las clases tengan lo mismo" | Persigue el error, no la simetría |

## ✅ Comprueba que lo entendiste

- [ ] Digo qué tipo de foto pide cada error de la primera tabla
- [ ] Explico por qué se cuentan cajas y no fotos
- [ ] Nombro un desbalance de mi dataset que no sea de clases

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Semana 10 — Mejorar los datos](../README.md) | [Objetos pequeños](02-objetos-pequenos.md) |
