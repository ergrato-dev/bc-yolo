# La CNN y el campo receptivo

> Una ventana de 3 × 3 no reconoce una taza. Muchas, una encima de otra, sí.

**Tiempo estimado**: 35 min

## 🎯 Objetivos

- Seguir las formas de una CNN capa por capa
- Calcular el campo receptivo
- Relacionarlo con el tamaño de tus objetos

## 1. Qué es una CNN

Una **red neuronal convolucional** (*convolutional neural network*, CNN) encadena convoluciones, cada una
con su activación. Las primeras capas encuentran bordes y manchas. Las siguientes combinan esos mapas en
esquinas, texturas y partes de objetos. Nadie le dice qué buscar: lo ajusta el entrenamiento.

## 2. Reducir a propósito

Entre convoluciones se reduce el tamaño, para gastar menos cálculo y mirar más lejos. Hay dos formas:

- **Max pooling**: de cada bloque de 2 × 2 se queda con el mayor. No tiene parámetros.
- **Convolución con stride 2**: reduce y aprende a la vez. Es la que usa YOLO.

Mientras el tamaño baja, la cantidad de canales sube: menos posiciones, con más información en cada una.

La red de la práctica 02:

| Capa | Salida | Parámetros |
|---|:--:|:--:|
| Entrada | 3 × 32 × 32 | — |
| Convolución, 16 kernels | 16 × 32 × 32 | 448 |
| Max pooling | 16 × 16 × 16 | 0 |
| Convolución, 32 kernels | 32 × 16 × 16 | 4640 |
| Max pooling | 32 × 8 × 8 | 0 |
| Convolución, 64 kernels | 64 × 8 × 8 | 18 496 |
| Máximo de cada mapa | 64 | 0 |
| Capa final | 3 | 195 |
| **Total** | | **23 779** |

Son 8 veces menos que los 196 867 de la semana 03. El penúltimo paso guarda el máximo de cada mapa: dice
**si** algo apareció, no **dónde**. Para clasificar es una ventaja. Para detectar no sirve, como verás en la
teoría 03.

## 3. El campo receptivo

El **campo receptivo** (*receptive field*) de un valor es la zona de la foto que puede influir en él.

![El campo receptivo crece de 3 a 8 y a 18 píxeles](../0-assets/02-campo-receptivo.svg)

Se calcula capa por capa con dos números que empiezan en 1: el campo y el **salto**, que es cuántos
píxeles de la foto separan dos valores vecinos.

```text
campo = campo + (kernel - 1) x salto
salto = salto x stride
```

| Capa | Kernel | Stride | Campo | Salto después |
|---|:--:|:--:|:--:|:--:|
| Convolución 1 | 3 | 1 | 1 + 2 × 1 = 3 | 1 |
| Pooling 1 | 2 | 2 | 3 + 1 × 1 = 4 | 2 |
| Convolución 2 | 3 | 1 | 4 + 2 × 2 = 8 | 2 |
| Pooling 2 | 2 | 2 | 8 + 1 × 2 = 10 | 4 |
| Convolución 3 | 3 | 1 | 10 + 2 × 4 = 18 | 4 |

Cada valor de la última convolución ve 18 × 18 píxeles.

## 4. Por qué te importa

- **Objeto más grande que el campo**: la red solo ve partes. Hace falta más profundidad o más reducción.
- **Objeto muy pequeño**: después de reducir 32 veces, algo de 16 píxeles ocupa medio valor. Casi
  desaparece.

Por eso un detector mira la foto a varias escalas a la vez.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `mat1 and mat2 shapes cannot be multiplied` en la capa final | Los canales de la última convolución no coinciden con `nn.Linear` | Imprime las formas capa por capa |
| `Output size is too small` | Demasiadas reducciones para el tamaño de la foto | Quita un pooling o usa una foto mayor |

## ✅ Comprueba que lo entendiste

- [ ] Calculo el campo de dos convoluciones de 3 × 3 con stride 1 seguidas (respuesta: 5)
- [ ] Explico qué gana y qué pierde la red al guardar solo el máximo de cada mapa
- [ ] Digo por qué los canales suben cuando el tamaño baja

---

| ← Anterior | Siguiente → |
|:---|---:|
| [La convolución](01-la-convolucion.md) | [De clasificar a detectar](03-de-clasificar-a-detectar.md) |
