# Hiperparámetros

> La red aprende millones de números. Tú eliges una docena, y de ellos solo unos pocos merecen tu tiempo.

**Tiempo estimado**: 20 min

## 🎯 Objetivos

- Distinguir un parámetro de un hiperparámetro
- Reconocer una tasa de aprendizaje mal elegida
- Decidir qué opción vale la pena probar primero

## 1. Lo que aprende la red y lo que eliges tú

Un **parámetro** es un número que la red ajusta al entrenar: los pesos. Un **hiperparámetro** es una opción que fijas antes y que la red no
toca: épocas, tamaño de entrada, lote, tasa de aprendizaje y cada aumento de la teoría 01.

La red no puede elegirlos sola. La única forma de saber si uno es mejor es entrenar otra vez y medir. Por eso son caros.

## 2. La tasa de aprendizaje

Dice cuánto se mueven los pesos en cada paso. La viste con una neurona en la semana 03. En un detector se llama `lr0`. Resultado real con
50 dibujos, hasta 50 épocas, entrada de 320 y paciencia de 30:

| `lr0` | Épocas | Mejor época | mAP50-95 en val |
|---|:--:|:--:|:--:|
| 0,00001 | 32 | 2 | 0,18 |
| 0,0001 | 50 | 47 | 0,89 |
| **0,001429** (automática) | 50 | 37 | **0,99** |
| 0,03 | 31 | 1 | 0,07 |

- **Muy baja**: casi no se mueve. Se detuvo por falta de mejora sin haber aprendido.
- **Baja**: aprende despacio. Su mejor época es casi la última: le faltaba tiempo.
- **Alta**: destruye los pesos que traía aprendidos. En la tercera época ya no detectaba nada.

Son las notas que calcula Ultralytics al entrenar. Por eso la automática da 0,99 aquí y tu `evaluate.py` puede dar una milésima distinta.

## 3. Lo que ya está resuelto

Ultralytics trae `optimizer=auto`: elige el optimizador y la tasa según tus clases y la duración del entrenamiento. En entrenamientos de
hasta 10 000 pasos usa AdamW con esta tasa:

```text
0,002 × 5 / (4 + clases)      con 3 clases: 0,001429
```

Para esa cuenta, un **paso** son 64 fotos, aunque tu lote sea menor. 100 fotos son 2 pasos por época, y 100 épocas, 200: tu proyecto
está muy por debajo de 10 000.

**Impacto**: con `auto`, si escribes `lr0=0.01` en Ultralytics, lo **ignora** y solo avisa con una línea al empezar. Mucha gente "prueba
tasas" así y compara entrenamientos idénticos. Tu `train.py --set lr0=...` elige también el optimizador para evitarlo.

La tabla muestra que la automática ya funciona. Aquí hay poco que ganar.

## 4. Qué probar primero

| Prioridad | Opción | Cuándo |
|:--:|---|---|
| 1 | Datos y etiquetas | Siempre que `error_report.md` muestre etiquetas malas o situaciones que faltan |
| 2 | `imgsz` | Pierdes objetos pequeños |
| 3 | Un aumento | Fallas en una condición que no está en train, como poca luz |
| 4 | `epochs` | La mejor época está entre las últimas |
| 5 | Tamaño del modelo | Las clases se confunden y tienes tiempo de sobra por foto |
| 6 | `lr0` | Casi nunca. Solo si las curvas se parecen a las de la tabla |

La primera fila gana casi siempre, y por eso la semana 10 es entera sobre datos. Los datos cuestan horas de tu trabajo. Los aumentos,
horas de máquina: esta semana aprovechas lo barato.

## 5. ¿Y una búsqueda automática?

Hay programas que prueban cientos de combinaciones. Ultralytics trae uno. No lo usas por tres razones:

- Cientos de entrenamientos no caben en Colab gratis.
- Con pocas fotos en val, entre cientos de intentos alguno gana por suerte. Lo calculas en la teoría 05.
- No te deja ninguna explicación. Tres experimentos bien elegidos, sí.

## 🧯 Errores comunes

| Síntoma | Causa | Qué haces |
|---|---|---|
| La nota cae a 0 en las primeras épocas | Tasa muy alta | Vuelve a la automática |
| La mejor época es la última | Le faltó tiempo | Sube `epochs`, igual para todos los experimentos |
| Cambias `lr0` y las notas son idénticas | `optimizer=auto` lo ignoró | Usa `train.py --set lr0=...` |

## ✅ Comprueba que lo entendiste

- [ ] Digo si estos son parámetros o hiperparámetros: épocas, un peso, `mosaic` (respuesta: hiperparámetro, parámetro, hiperparámetro)
- [ ] Calculo la tasa automática con 6 clases (respuesta: 0,001)
- [ ] Explico por qué `lr0` está al final de la lista

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Aumento de datos](01-aumento-de-datos.md) | [Experimentos que responden algo](03-experimentos-que-responden-algo.md) |
