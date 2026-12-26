# La función de pérdida

> Para mejorar necesitas un número que diga qué tan mal vas. Ese número es la pérdida, y de su diseño
> depende lo que la red aprende.

**Tiempo estimado**: 30 min

## 🎯 Objetivos

- Explicar por qué se entrena con la pérdida y no con la exactitud
- Calcular la entropía cruzada de una respuesta
- Leer la salida de un softmax sin confundirla con certeza

## 1. Exactitud y pérdida

La **exactitud** (*accuracy*) es la fracción de aciertos: 8 de 10 es 0,8. Es fácil de entender, pero no
sirve para ajustar pesos: si mueves un peso un poco, casi siempre el número de aciertos queda igual y no
sabes si ibas bien.

La **pérdida** (*loss*) cambia con cualquier ajuste, por pequeño que sea. Mide qué tan lejos está la
respuesta de la correcta. **Menos es mejor**, y 0 es perfecto.

## 2. Entropía cruzada

La pérdida habitual para clasificar es la **entropía cruzada** (*cross entropy*). Para una foto:

```text
pérdida = -ln(probabilidad que diste a la clase correcta)
```

`ln` es el logaritmo natural, `math.log` en Python. Lo que importa es su comportamiento:

| Probabilidad dada a la correcta | Pérdida | Lectura |
|:--:|:--:|---|
| 0,99 | 0,01 | Acertó con seguridad |
| 0,69 | 0,37 | Acertó con dudas |
| 0,50 | 0,69 | Indecisa entre dos |
| 0,01 | 4,61 | Se equivocó con seguridad |

Equivocarse con seguridad cuesta mucho más que dudar. La pérdida de un grupo de fotos es la media.

## 3. Varias clases: logits y softmax

La red entrega un número por clase, de cualquier tamaño. Se llaman **logits**. El **softmax** los
convierte en valores entre 0 y 1 que suman 1:

```text
logits   circulo 2,0   cuadrado 1,0   triangulo 0,0
softmax  circulo 0,67  cuadrado 0,24  triangulo 0,09
```

Si la foto era un círculo, la pérdida es -ln(0,665) = 0,41.

**En PyTorch, `cross_entropy` recibe los logits, no el softmax.** Lo aplica por dentro, de una forma más
exacta. Si lo aplicas tú antes, no hay error, pero la red aprende peor.

## 4. El valor de una red que no sabe nada

Con 3 clases, repartir por igual da 1/3 a cada una y una pérdida de -ln(1/3) = 1,10. Con 5 clases es
1,61. Es una referencia útil: si tu pérdida no baja de ese número, la red no está aprendiendo.

La exactitud también necesita referencia. Si 90 de cada 100 recortes son tazas, responder siempre
"taza" acierta el 90 % sin mirar la foto. Esa es la **línea base** (*baseline*), y tu modelo debe
superarla.

## 5. Una probabilidad alta no es una garantía

El softmax reparte el 100 % entre las clases que conoce. No existe "ninguna de las anteriores". En la
práctica 03, una red que solo conoce figuras mira la foto de un bus y responde "triángulo" con 0,93.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| La pérdida baja muy lento y se queda alta | Aplicaste softmax antes de `cross_entropy` | Entrega los logits |
| `expected target dtype to be Long or Byte, but got Float` | Las etiquetas son decimales | Usa enteros: 0, 1, 2 |
| Exactitud alta y modelo inútil | Una clase domina los datos | Compara con la línea base |

## ✅ Comprueba que lo entendiste

- [ ] Explico por qué no se entrena con la exactitud
- [ ] Sé qué pérdida tiene una red de 4 clases que no sabe nada (respuesta: 1,39)
- [ ] Sé qué recibe `cross_entropy`

---

| ← Anterior | Siguiente → |
|:---|---:|
| [La neurona y la red](01-la-neurona-y-la-red.md) | [El gradiente](03-el-gradiente.md) |
