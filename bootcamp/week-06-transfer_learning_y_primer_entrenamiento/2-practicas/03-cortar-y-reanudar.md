# Práctica 03 — Cortar y reanudar

> Provocas el corte en tu equipo, donde no cuesta nada, para que en Colab no te sorprenda.

**Tiempo estimado**: 35 min

## 🎯 Qué vas a conseguir

- Un entrenamiento cortado a la mitad y terminado después
- Saber qué guarda `last.pt` y cuándo deja de servir para reanudar

## 📋 Antes de empezar

Termina la [práctica 02](02-comparar-puntos-de-partida.md) y lee [Colab y los cortes](../1-teoria/04-colab-y-los-cortes.md).

## Paso 1: Cortar un entrenamiento

La variante `cut` dura 12 épocas. Ejecútala y pulsa **Ctrl + C** cuando veas pasar la época 6 o la 7:

```bash
cd ~/code/vision
uv run python try_train.py cut
```

El programa termina con `KeyboardInterrupt`. Comprueba hasta dónde llegó:

```bash
cd ~/code/vision
cut -d, -f1 runs/try/cut/results.csv | tail -n 1
# 7
```

`cut -d, -f1` es una orden de la terminal que muestra la primera columna de un archivo separado por comas. Que se llame
igual que la variante es casualidad.

## Paso 2: Mirar dentro de last.pt

**Por qué**: así entiendes qué hace posible continuar.

```bash
cd ~/code/vision
uv run python -c "
import torch
last = torch.load('runs/try/cut/weights/last.pt', map_location='cpu', weights_only=False)
print(last['epoch'], last['optimizer'] is not None)
"
# 6 True
ls -lh runs/try/cut/weights
# ... 25M ... best.pt
# ... 25M ... last.pt
```

- La época es 6 y no 7 porque el archivo cuenta desde 0.
- `True` indica que está el estado del **optimizador**: lo que recuerda de los pasos anteriores para decidir el tamaño del
  siguiente. Por eso el archivo pesa 25 MB y no 5.
- `weights_only=False` puede ejecutar código al abrir el archivo. Es aceptable porque lo creaste tú.

## Paso 3: Reanudar

```bash
cd ~/code/vision
uv run python -c "from ultralytics import YOLO; YOLO('runs/try/cut/weights/last.pt').train(resume=True)"
# ...
# Resuming training runs/try/cut/weights/last.pt from epoch 8 to 12 total epochs
# ...
# 5 epochs completed in 0.005 hours.
```

No repites las opciones: `last.pt` también las guarda. **Verifica** que están las 12 épocas, sin huecos ni repetidas:

```bash
cd ~/code/vision
cut -d, -f1 runs/try/cut/results.csv | tr '\n' ' '
# epoch 1 2 3 4 5 6 7 8 9 10 11 12
```

## Paso 4: Mirar last.pt otra vez

Repite el comando del paso 2, ahora con el entrenamiento terminado:

```bash
cd ~/code/vision
uv run python -c "
import torch
last = torch.load('runs/try/cut/weights/last.pt', map_location='cpu', weights_only=False)
print(last['epoch'], last['optimizer'] is not None)
"
# -1 False
```

La época `-1` significa **terminado**. El optimizador ya no está y el archivo bajó a 5 MB: sirve para detectar, no para
continuar.

> ⚠️ **No ejecutes otra vez el comando del paso 3.** Con un entrenamiento terminado, Ultralytics 8.4.248 no avisa: descarga
> un dataset de ejemplo y empieza a entrenar otro modelo en `runs/detect/`. Si te pasó, borra esa carpeta con
> `cd ~/code/vision && rm -r runs/detect`.

En el proyecto, tu función `next_step` mira esta época para que el error no sea posible.

## Paso 5: ¿Es igual que sin corte?

No exactamente. Al reanudar se recuperan los pesos y el optimizador, pero el azar del aumento de datos empieza en otro
punto. Al repetir `cut` sin interrupción, y cortado en la época 1, la nota final fue 0,811 y 0,838. Ninguna es "la
correcta": es la variación normal entre dos entrenamientos.

Por eso el informe del proyecto pregunta si hubo cortes.

## ✅ Resultado

- [ ] Mi `results.csv` tiene las épocas 1 a 12, una vez cada una
- [ ] Sé qué significan la época `-1` y un `last.pt` de 25 MB
- [ ] No hay nada nuevo que guardar en git: `git status --short` no imprime nada

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `Resume checkpoint not found` | Cortaste antes de terminar la época 1 | Ejecuta `cut` de nuevo y espera más |
| Terminó antes de que lo cortaras | Tu equipo es rápido | Ejecuta `cut` otra vez y corta en la época 3 |
| Aparecen clases como `elephant` | Reanudaste un entrenamiento terminado | Borra `runs/detect` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 02 — Comparar puntos de partida](02-comparar-puntos-de-partida.md) | [Práctica 04 — Preparar Colab](04-preparar-colab.md) |
