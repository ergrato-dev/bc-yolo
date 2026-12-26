# Práctica 02 — Autograd y tasa de aprendizaje

> PyTorch calcula los gradientes por ti. Primero compruebas que le salen iguales que a ti y después
> provocas los dos errores más frecuentes.

**Tiempo estimado**: 45 min

## 🎯 Qué vas a conseguir

- La confirmación de que autograd coincide con tu cálculo
- Ver qué pasa si no borras los gradientes
- Comparar tres tasas de aprendizaje

## 📋 Antes de empezar

Termina la [práctica 01](01-una-neurona-a-mano.md): este código importa `neuron.py`.

## Paso 1: Comparar gradientes

**Por qué**: es la misma neurona, con los mismos datos. Si los números coinciden, puedes confiar en
autograd para redes que no podrías calcular a mano. Crea `autograd_neuron.py`:

```python
"""La misma neurona, con los gradientes calculados por PyTorch."""

import torch
from torch import nn

from neuron import BRIGHTNESS, IS_DAY, gradient

x = torch.tensor(BRIGHTNESS, dtype=torch.float32)
y = torch.tensor(IS_DAY, dtype=torch.float32)
loss_function = nn.BCEWithLogitsLoss()

w = torch.tensor(2.0, requires_grad=True)
b = torch.tensor(-1.0, requires_grad=True)

loss = loss_function(w * x + b, y)
loss.backward()
print(f"pérdida: {loss.item():.3f}")
print(f"PyTorch: {w.grad.item():.4f} {b.grad.item():.4f}")
print("a mano: ", *(f"{slope:.4f}" for slope in gradient(2.0, -1.0)))

# Una segunda llamada SUMA al gradiente anterior en lugar de reemplazarlo.
loss_function(w * x + b, y).backward()
print(f"sin borrar: {w.grad.item():.4f}")
```

- `BCEWithLogitsLoss` es la entropía cruzada para dos clases. Recibe `z`, sin sigmoide.
- `.item()` saca el número de un tensor de un solo valor.

```bash
cd ~/code/vision
uv run python autograd_neuron.py
# pérdida: 0.480
# PyTorch: -0.0974 -0.0175
# a mano:  -0.0974 -0.0175
# sin borrar: -0.1948
```

**Verifica**: las dos filas de gradientes son iguales. La última línea es el doble, 2 × (-0,0974),
porque `backward` sumó en lugar de reemplazar. Para eso existe `zero_grad`.

## Paso 2: Comparar tasas

Crea `learning_rate.py`:

```python
"""Compara tasas de aprendizaje con un optimizador de PyTorch."""

import torch
from torch import nn

from neuron import BRIGHTNESS, IS_DAY

x = torch.tensor(BRIGHTNESS, dtype=torch.float32)
y = torch.tensor(IS_DAY, dtype=torch.float32)
loss_function = nn.BCEWithLogitsLoss()

for rate in (0.01, 1.0, 100.0):
    w = torch.tensor(2.0, requires_grad=True)
    b = torch.tensor(-1.0, requires_grad=True)
    optimizer = torch.optim.SGD([w, b], lr=rate)
    losses = []
    for _ in range(50):
        loss = loss_function(w * x + b, y)
        losses.append(loss.item())
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
    print(f"tasa {rate:>6}:", *(f"{value:7.3f}" for value in losses[:5]), "... paso 50:", f"{losses[-1]:.3f}")
```

`torch.optim.SGD` recibe la lista de parámetros y la tasa. Su `step()` hace la resta que escribiste a
mano.

```bash
cd ~/code/vision
uv run python learning_rate.py
# tasa   0.01:   0.480   0.480   0.479   0.479   0.479 ... paso 50: 0.475
# tasa    1.0:   0.480   0.470   0.463   0.456   0.450 ... paso 50: 0.288
# tasa  100.0:   0.480   1.652  22.720   5.696  13.733 ... paso 50: 0.000
```

**Verifica**:

- Con 0,01 casi no avanza.
- Con 1,0 baja en cada paso. Son los mismos valores de la práctica 01.
- Con 100 salta hasta 22,720, muy por encima del inicio.

## Paso 3: Desconfiar de un buen final

La tasa 100 termina en 0,000. ¿Es la mejor? Aquí tuvo suerte: hay solo dos parámetros y los ocho datos
se separan perfectamente, así que un peso enorme acierta en todos. En una red de verdad, esos saltos
suelen terminar en una red que no aprende. Lo ves en la práctica 04, donde una tasa alta deja la
exactitud en 0,33.

**Conclusión**: mira la curva completa, no solo el último número.

## Paso 4: Guardar tu trabajo

```bash
cd ~/code/vision
git add autograd_neuron.py learning_rate.py
git commit -m "feat: compare autograd and learning rates"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Los gradientes de PyTorch y los tuyos coinciden
- [ ] Explico el -0,1948
- [ ] Sé reconocer una tasa muy baja y una muy alta

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `element 0 of tensors does not require grad` | Falta `requires_grad=True` | Agrégalo a `w` y `b` |
| `result type Float can't be cast to the desired output type Long` | Las respuestas `y` quedaron como enteros | Crea el tensor con `dtype=torch.float32` |
| Se imprimen las líneas de `neuron.py` | Falta `if __name__ == "__main__":` en ese archivo | Cópialo de la práctica 01 |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 01 — Una neurona a mano](01-una-neurona-a-mano.md) | [Práctica 03 — Ciclo de entrenamiento](03-ciclo-de-entrenamiento.md) |
