# El ciclo de entrenamiento

> Cinco líneas que se repiten. Son las mismas para tu clasificador de esta semana y para YOLO en la
> semana 06.

**Tiempo estimado**: 40 min

## 🎯 Objetivos

- Ordenar los cinco pasos del ciclo y explicar cada uno
- Distinguir época, lote y paso
- Leer dos curvas y decir qué está pasando

## 1. Los cinco pasos

![Los cinco pasos del ciclo de entrenamiento](../0-assets/03-ciclo.svg)

```python
for images, labels in loader:                 # 1. tomar un lote
    loss = cross_entropy(model(images), labels)  # 2. predecir y medir
    optimizer.zero_grad()                     # 3. borrar las pendientes anteriores
    loss.backward()                           # 4. calcular las nuevas
    optimizer.step()                          # 5. ajustar los pesos
```

| Término | Significado | Con 600 fotos y lotes de 32 |
|---|---|---|
| **Paso** (*step*) | Un ajuste de los pesos | 1 lote |
| **Época** (*epoch*) | Una vuelta completa a los datos | 19 pasos |

En cada época los datos se **barajan**. Si la red viera primero todos los círculos y después todos los
cuadrados, al final de cada vuelta favorecería lo último que vio.

## 2. Entrenamiento y validación

Una red puede memorizar las respuestas de sus fotos. Para saber si aprendió, se mide con fotos que no
usó para ajustar pesos:

- **Entrenamiento** (*train*): ajusta los pesos.
- **Validación** (*val*): solo mide. Sirve para elegir la época y la tasa.

Al medir se usan `model.eval()`, que pone las capas en modo de uso, y `torch.no_grad()`, que evita
guardar operaciones que nadie va a recorrer.

## 3. La fuga de datos

**Fuga** (*leakage*) es que la validación contenga algo que la red ya vio. El caso típico: tomas diez
fotos seguidas de la misma taza y las repartes al azar. Las de validación son casi copias de las de
entrenamiento y la exactitud sale altísima, pero es falsa.

La solución es separar por **situación**, no por foto: entrenamiento en una mesa y validación en otra,
o en otro momento del día.

## 4. Leer las curvas

![Tres pares de curvas: aprende, memoriza y no aprende](../0-assets/04-curvas.svg)

| Entrenamiento | Validación | Qué pasa | Qué hacer |
|---|---|---|---|
| Baja | Baja | Aprende | Seguir mientras mejore |
| Baja | Deja de bajar o sube | **Sobreajuste** (*overfitting*): memoriza | Más datos variados; quedarse con la mejor época |
| No baja | No baja | **Subajuste** (*underfitting*), tasa mala o etiquetas mal puestas | Revisar datos y tasa |

Por eso no se guarda el modelo de la última época, sino el de **menor pérdida de validación**.

Como la validación se usa para elegir, su resultado queda un poco optimista. Un tercer grupo, **prueba**
(*test*), se mira una sola vez al final. Lo separas en la semana 05.

## 5. Guardar un modelo

Se guardan los pesos (`state_dict`) y los nombres de las clases **en su orden**: la red responde "clase
1" y sin la lista no sabes qué es.

Los archivos `.pt` usan **pickle**, un formato de Python que puede ejecutar código al abrirse. Usa
`torch.load(ruta, weights_only=True)` y no abras pesos de origen desconocido.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Validación casi perfecta y falla en la calle | Fuga de datos | Separa por situación |
| Resultados distintos en cada ejecución | Pesos iniciales y orden al azar | Fija la semilla con `torch.manual_seed(0)` |
| Las clases salen cambiadas | Otro orden al cargar | Guarda la lista junto a los pesos |

## ✅ Comprueba que lo entendiste

- [ ] Digo los cinco pasos en orden
- [ ] Calculo los pasos por época con 200 fotos y lotes de 16 (respuesta: 13)
- [ ] Explico por qué diez fotos seguidas no se reparten al azar

---

| ← Anterior | Siguiente → |
|:---|---:|
| [El gradiente](03-el-gradiente.md) | [Práctica 01 — Una neurona a mano](../2-practicas/01-una-neurona-a-mano.md) |
