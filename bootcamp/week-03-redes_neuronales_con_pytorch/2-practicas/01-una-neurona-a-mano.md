# Práctica 01 — Una neurona a mano

> Vas a entrenar una neurona sin PyTorch, para ver cada número que después una librería te va a ocultar.

**Tiempo estimado**: 1 h

## 🎯 Qué vas a conseguir

- Una neurona que distingue día y noche por el brillo
- Gradientes medidos por ti
- Pruebas con números calculados a mano

## 📋 Antes de empezar

Termina la [Semana 02](../../week-02-opencv_geometria_y_video/README.md) y lee
[La neurona y la red](../1-teoria/01-la-neurona-y-la-red.md),
[La función de pérdida](../1-teoria/02-la-funcion-de-perdida.md) y
[El gradiente](../1-teoria/03-el-gradiente.md). Actualiza tu copia del bootcamp:

```bash
cd ~/code/bc-yolo
git pull
```

Todos los archivos se crean en `~/code/vision`. No hay nada que instalar: PyTorch llegó en la semana 01.

## Paso 1: Calcular a mano

**Por qué**: necesitas un resultado conocido para comprobar el código. Con `w = 2` y `b = -1`, calcula
`z` para una foto de brillo 0,9. Después di si la respuesta se acerca más a noche (0) o a día (1).

<details>
<summary>Ver respuesta</summary>

z = 2 × 0,9 − 1 = 0,8. Es positivo, así que la sigmoide pasa de 0,5: da 0,69, más cerca de día.

</details>

## Paso 2: Escribir la neurona

Crea `neuron.py`:

```python
"""Una neurona que decide si una foto es de día a partir de su brillo medio."""

import numpy as np

# Brillo medio de ocho fotos, de 0 (negro) a 1 (blanco), y su respuesta: 1 es día y 0 es noche.
BRIGHTNESS = np.array([0.10, 0.18, 0.25, 0.32, 0.55, 0.63, 0.78, 0.90])
IS_DAY = np.array([0, 0, 0, 0, 1, 1, 1, 1])


def predict(x, w, b):
    """Suma ponderada y sigmoide: devuelve un número entre 0 y 1."""
    return 1 / (1 + np.exp(-(w * x + b)))


def loss(w, b):
    """Entropía cruzada media: crece cuando la neurona se equivoca con seguridad."""
    p = predict(BRIGHTNESS, w, b)
    return float(np.mean(-(IS_DAY * np.log(p) + (1 - IS_DAY) * np.log(1 - p))))


def gradient(w, b, h=1e-5):
    """Mueve un poco cada parámetro y mide cuánto cambia la pérdida."""
    slope_w = (loss(w + h, b) - loss(w - h, b)) / (2 * h)
    slope_b = (loss(w, b + h) - loss(w, b - h)) / (2 * h)
    return slope_w, slope_b


def train(steps=2000, rate=1.0):
    """Descenso de gradiente: da pasos en contra de la pendiente."""
    w, b = 2.0, -1.0
    for step in range(steps + 1):
        if step in (0, 1, 10, 100, 1000, steps):
            print(f"paso {step:>4}  w={w:6.2f}  b={b:6.2f}  pérdida={loss(w, b):.3f}")
        slope_w, slope_b = gradient(w, b)
        w -= rate * slope_w
        b -= rate * slope_b
    return w, b


if __name__ == "__main__":
    w, b = train()
    print("frontera entre noche y día:", round(-b / w, 2))
    for x in (0.20, 0.42, 0.80):
        print(f"brillo {x:.2f} -> día {predict(x, w, b):.3f}")
```

- `np.exp(-z)` calcula `e` elevado a `-z` para todas las fotos a la vez.
- En `loss`, si la foto es de día solo cuenta `log(p)`; si es de noche, solo `log(1 - p)`. Es la
  entropía cruzada para dos clases.
- `gradient` no usa ninguna fórmula: prueba un poco a cada lado y compara.

## Paso 3: Probarla

**Por qué**: un gradiente mal calculado no da error, solo entrena mal. Aquí lo comparas con la fórmula
exacta, que para esta neurona es la media de `(respuesta - correcta) × entrada`. Crea
`test_neuron.py`:

```python
"""Pruebas de neuron.py con números calculados a mano."""

import numpy as np

from neuron import BRIGHTNESS, IS_DAY, gradient, loss, predict

# z = 2 x 0,9 - 1 = 0,8 y la sigmoide de 0,8 es 0,69.
assert round(float(predict(0.9, 2.0, -1.0)), 2) == 0.69
assert predict(0.5, 2.0, -1.0) == 0.5

# La pendiente medida coincide con la fórmula exacta: media de (p - y) * x.
error = predict(BRIGHTNESS, 2.0, -1.0) - IS_DAY
assert np.isclose(gradient(2.0, -1.0)[0], np.mean(error * BRIGHTNESS))
assert np.isclose(gradient(2.0, -1.0)[1], np.mean(error))

# Un paso en contra del gradiente baja la pérdida.
slope_w, slope_b = gradient(2.0, -1.0)
assert loss(2.0 - slope_w, -1.0 - slope_b) < loss(2.0, -1.0)

print("Todas las pruebas pasaron.")
```

```bash
cd ~/code/vision
uv run python test_neuron.py
# Todas las pruebas pasaron.
```

## Paso 4: Entrenarla

```bash
cd ~/code/vision
uv run python neuron.py
# paso    0  w=  2.00  b= -1.00  pérdida=0.480
# paso    1  w=  2.10  b= -0.98  pérdida=0.470
# paso   10  w=  2.77  b= -1.15  pérdida=0.417
# paso  100  w=  6.60  b= -2.89  pérdida=0.211
# paso 1000  w= 16.48  b= -7.18  pérdida=0.049
# paso 2000  w= 20.54  b= -8.93  pérdida=0.028
# frontera entre noche y día: 0.43
# brillo 0.20 -> día 0.008
# brillo 0.42 -> día 0.425
# brillo 0.80 -> día 0.999
```

**Verifica** tres cosas:

1. La pérdida siempre baja, rápido al principio y lento al final.
2. La frontera, 0,43, quedó entre la noche más clara (0,32) y el día más oscuro (0,55). Nadie se la dio.
   Es el brillo donde `w × x + b = 0`, o sea `-b / w`.
3. Con 0,42, casi en la frontera, la neurona duda: 0,425.

## Paso 5: Romperla

**Por qué**: reconocer el error ahora te ahorra horas después. En `train`, cambia `w -= rate * slope_w`
por `w += rate * slope_w` y ejecuta `neuron.py` otra vez. La pérdida sube en cada fila,
0,489, 0,600, 5,306, y termina en `nan`: `w` camina cuesta arriba. **Vuelve a poner** `-=`.

## Paso 6: Guardar tu trabajo

```bash
cd ~/code/vision
git add neuron.py test_neuron.py
git commit -m "feat: add hand-written neuron"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Las pruebas pasan
- [ ] La pérdida final es 0,028
- [ ] Sé de dónde sale la frontera 0,43

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `ModuleNotFoundError: No module named 'neuron'` | El archivo está en otra carpeta | Déjalo en `~/code/vision` |
| La pérdida sube | Sumas la pendiente en lugar de restarla | Usa `-=` |
| `divide by zero encountered in log` | La tasa es enorme y la respuesta llegó a 0 o 1 exactos | Vuelve a `rate=1.0` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [El ciclo de entrenamiento](../1-teoria/04-el-ciclo-de-entrenamiento.md) | [Práctica 02 — Autograd y tasa de aprendizaje](02-autograd-y-tasa.md) |
