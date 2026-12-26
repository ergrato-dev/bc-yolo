# La neurona y la red

> Una red neuronal no tiene nada de mágico: multiplica, suma y repite. Lo difícil es encontrar los
> números por los que multiplica, y de eso trata esta semana.

**Tiempo estimado**: 35 min

## 🎯 Objetivos

- Calcular a mano la salida de una neurona
- Explicar para qué sirve una función de activación
- Contar los parámetros de una red pequeña

## 1. Qué problema resuelve

Quieres saber si una foto es de día o de noche a partir de su brillo medio. Podrías escribir
`if brillo > 0.5`, pero ¿por qué 0,5? Una **neurona** hace esa misma decisión con dos números que se
ajustan con ejemplos, en lugar de elegirlos tú.

## 2. El cálculo de una neurona

![Una neurona: multiplica, suma y aplica la sigmoide](../0-assets/01-neurona.svg)

1. **Suma ponderada**: `z = w × x + b`. `w` es el **peso** (*weight*): cuánto importa la entrada. `b`
   es el **sesgo** (*bias*): un número que mueve la frontera.
2. **Activación**: una función que transforma `z`. Aquí es la **sigmoide**, que lleva cualquier número
   al rango de 0 a 1.

Ejemplo con brillo 0,9, `w = 2` y `b = -1`:

```text
z = 2 x 0,9 - 1 = 0,8
sigmoide(0,8) = 1 / (1 + e^-0,8) = 0,69
```

La neurona responde "día" con 0,69. La `e` es una constante, 2,718..., y en Python se calcula con
`np.exp`. No necesitas memorizar la fórmula, solo esta tabla:

| z | Sigmoide | Lectura |
|:--:|:--:|---|
| -4 | 0,02 | Casi seguro que no |
| 0 | 0,50 | Indecisa |
| 4 | 0,98 | Casi seguro que sí |

## 3. Varias entradas

Con más entradas, cada una tiene su peso y todo se suma:

```text
z = w1 x1 + w2 x2 + ... + wn xn + b
```

Una foto de 32 × 32 a color tiene 32 × 32 × 3 = 3072 números. Una neurona que la mira completa tiene
3072 pesos y 1 sesgo.

## 4. De la neurona a la red

Una **capa** (*layer*) es un grupo de neuronas que miran las mismas entradas. Una **red** encadena
capas: la salida de una es la entrada de la siguiente. Las capas del medio se llaman **ocultas**.

Entre capas va una activación. La más usada es **ReLU**: deja pasar los positivos y convierte los
negativos en 0. **Sin ella, varias capas equivalen a una sola**, porque sumar sumas ponderadas da otra
suma ponderada. La activación es lo que permite aprender formas que no se separan con una línea recta.

La red de esta semana:

| Paso | Forma | Parámetros |
|---|:--:|---|
| Foto | `(3, 32, 32)` | — |
| Aplanar (*flatten*) | `(3072,)` | 0 |
| Capa oculta de 64 | `(64,)` | 3072 × 64 + 64 = 196 672 |
| ReLU | `(64,)` | 0 |
| Salida de 3 clases | `(3,)` | 64 × 3 + 3 = 195 |

Los **parámetros** son todos los pesos y sesgos: 196 867. Entrenar es encontrar un buen valor para cada
uno.

## 5. Qué pierde al aplanar

Al convertir la foto en una lista, la red deja de saber qué píxel estaba al lado de cuál. Si la taza
se mueve, para la red es otra lista de números. En la semana 04 verás la **convolución**, que resuelve
eso y es la base de YOLO.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `mat1 and mat2 shapes cannot be multiplied` | La capa espera otra cantidad de entradas | Revisa el tamaño de la foto: canales × alto × ancho |
| Más capas no mejoran nada | Falta la activación entre ellas | Agrega ReLU |

## ✅ Comprueba que lo entendiste

- [ ] Calculo `z` con x = 0,5, w = 2 y b = -1 (respuesta: 0, y la sigmoide da 0,5)
- [ ] Cuento los parámetros de una capa de 10 entradas y 4 neuronas (respuesta: 44)
- [ ] Explico qué pasa si quito ReLU

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Semana 03 — Redes neuronales con PyTorch](../README.md) | [La función de pérdida](02-la-funcion-de-perdida.md) |
