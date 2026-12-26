# El gradiente

> Estás en una montaña con niebla y quieres bajar. No ves el valle, pero sientes hacia dónde se inclina
> el suelo. Das un paso cuesta abajo y repites. Así aprende una red.

**Tiempo estimado**: 35 min

## 🎯 Objetivos

- Explicar qué es un gradiente sin fórmulas de cálculo
- Dar a mano un paso de descenso
- Reconocer una tasa de aprendizaje mala

## 1. Medir la pendiente

La pregunta es: si subo un poco este peso, ¿la pérdida sube o baja? Puedes medirlo:

```text
pendiente = (pérdida con w + 0,00001  -  pérdida con w - 0,00001) / 0,00002
```

- **Positiva**: subir el peso empeora. Hay que bajarlo.
- **Negativa**: subir el peso mejora. Hay que subirlo.
- **Cerca de 0**: ese peso casi no influye en este punto.

El **gradiente** (*gradient*) es la lista de las pendientes de todos los parámetros.

## 2. El paso

![Descenso de gradiente con tres tasas de aprendizaje](../0-assets/02-descenso.svg)

Cada peso se mueve **en contra** de su pendiente:

```text
w nuevo = w - tasa x pendiente
```

En la práctica 01, con `w = 2`, la pendiente es -0,0974. Con tasa 1:

```text
2 - 1 x (-0,0974) = 2,10
```

La pérdida pasa de 0,480 a 0,470. Poco, pero se repite miles de veces. Este método se llama **descenso
de gradiente** (*gradient descent*).

## 3. La tasa de aprendizaje

La **tasa de aprendizaje** (*learning rate*) es el tamaño del paso, y es el ajuste que más influye:

| Tasa | Qué ves |
|---|---|
| Muy baja | La pérdida baja, pero tan lento que parece quieta |
| Adecuada | Baja rápido al principio y se estabiliza |
| Muy alta | Salta de un valor a otro, sube o termina en `nan` |

`nan` significa *not a number*: los números crecieron tanto que el resultado dejó de ser válido. No hay
una tasa correcta para todo. Se prueba, cambiando por factores de 3 o de 10.

## 4. Por qué PyTorch

Medir pendientes una por una exige dos cálculos por parámetro. Con 196 867 parámetros serían casi
400 000 pasadas para dar **un solo paso**.

PyTorch recuerda las operaciones que hiciste y las recorre al revés para obtener todas las pendientes
en una pasada. Se llama **retropropagación** (*backpropagation*), y la parte de PyTorch que la hace es
**autograd**.

| Código | Qué hace |
|---|---|
| `requires_grad=True` | Pide recordar las operaciones de ese tensor. En las capas de `nn` ya viene activado |
| `loss.backward()` | Calcula las pendientes y las deja en `.grad` |
| `optimizer.step()` | Mueve los pesos en contra de la pendiente |
| `optimizer.zero_grad()` | Borra las pendientes anteriores |

`backward` **suma** a lo que ya había en `.grad`. Si olvidas `zero_grad`, cada paso arrastra los
anteriores y no aparece ningún error.

El **optimizador** es quien da el paso. Aquí usas `SGD`, el descenso que acabas de ver. La S viene de
*stochastic*: cada paso mira solo un grupo de fotos al azar.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| La pérdida es `nan` o salta | Tasa muy alta | Divídela entre 10 |
| La pérdida no se mueve | Tasa muy baja, o falta `optimizer.step()` | Multiplícala por 10 y revisa el ciclo |
| `element 0 of tensors does not require grad` | Calculaste la pérdida dentro de `torch.no_grad()` | Entrena fuera de ese bloque |

## ✅ Comprueba que lo entendiste

- [ ] Con `w = 5`, pendiente 2 y tasa 0,1, calculo el nuevo peso (respuesta: 4,8)
- [ ] Explico por qué se resta y no se suma
- [ ] Sé qué pasa si olvido `zero_grad`

---

| ← Anterior | Siguiente → |
|:---|---:|
| [La función de pérdida](02-la-funcion-de-perdida.md) | [El ciclo de entrenamiento](04-el-ciclo-de-entrenamiento.md) |
