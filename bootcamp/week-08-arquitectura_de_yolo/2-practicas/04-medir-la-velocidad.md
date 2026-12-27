# Práctica 04 — Medir la velocidad

> "Es rápido" no es una medida. Tampoco lo es la primera foto.

**Tiempo estimado**: 30 min

## 🎯 Qué vas a conseguir

- `latency.py`, que mide cuánto tarda la red en tu equipo
- El tiempo de nano y de small, a 320 y a 640

## 📋 Antes de empezar

- Termina la [práctica 03](03-un-mini-detector.md)
- Lee [Nano o small](../1-teoria/05-nano-o-small.md)
- Cierra el navegador, los videos y cualquier entrenamiento: todo lo que corre a la vez cambia la medida

## Paso 1: Medir bien

**Por qué**: cronometrar una sola foto engaña. La primera pasada reserva memoria y siempre tarda más. Cada una de las siguientes varía
según lo que haga el equipo.

Crea `latency.py`:

```python
"""Mide cuánto tarda la red en procesar una imagen. El proyecto importa este módulo.

Uso:
    uv run python latency.py models/yolo26n.pt models/yolo26s.pt
"""

import sys
import time
from statistics import median, quantiles

import torch
from ultralytics import YOLO


@torch.inference_mode()
def measure(network, size=640, warmup=5, runs=30):
    """Milisegundos de cada pasada, sin contar las primeras."""
    image, times = torch.zeros(1, 3, size, size), []
    for turn in range(warmup + runs):
        start = time.perf_counter()
        network(image)
        if turn >= warmup:
            times.append((time.perf_counter() - start) * 1000)
    return times


def main():
    if len(sys.argv) < 2:
        raise SystemExit("Uso: latency.py PESOS [PESOS ...]")
    print(f"CPU, {torch.get_num_threads()} hilos")
    for path in sys.argv[1:]:
        # fuse une cada convolución con su normalización, como hace predict.
        network = YOLO(path).model.eval().fuse(verbose=False)
        for size in (320, 640):
            times = measure(network, size)
            print(f"{path:<20} {size}  mediana {median(times):6.1f} ms  p95 {quantiles(times, n=20)[-1]:6.1f} ms")


if __name__ == "__main__":
    main()
```

- `warmup` son pasadas de calentamiento: se hacen y no se cuentan.
- `perf_counter` es un reloj pensado para medir intervalos cortos.
- La **mediana** es el valor de la mitad. Una pausa del sistema no la mueve, y a la media sí.
- El **p95** es el tiempo que no superan el 95 % de las pasadas. Dice qué tan mal puede ir.

## Paso 2: Comparar

```bash
cd ~/code/vision
uv run python latency.py models/yolo26n.pt models/yolo26s.pt
# CPU, 4 hilos
# models/yolo26n.pt    320  mediana   17.9 ms  p95   22.6 ms
# models/yolo26n.pt    640  mediana   45.6 ms  p95   58.2 ms
# models/yolo26s.pt    320  mediana   36.1 ms  p95   42.9 ms
# models/yolo26s.pt    640  mediana  122.9 ms  p95  137.7 ms
```

Tus números son otros: dependen de tu procesador. Ejecuta el comando **dos veces**. En la prueba, la segunda dio 19.5, 51.4, 32.2 y
115.2 ms.

**Verifica**: la diferencia entre tus dos ejecuciones es menor que la diferencia entre nano y small. Si no, algo más está usando el
procesador.

## Paso 3: Leer el resultado

Calcula con tus números:

1. Cuántas veces más tarda small que nano, a 640. En la prueba, 122,9 / 45,6 = 2,7. Tiene casi 4 veces más parámetros: **el tiempo no
   crece igual que el tamaño**.
2. Cuántas veces más tarda 640 que 320 en nano. En la prueba, 2,5, aunque la foto tiene 4 veces más píxeles.
3. Cuántas fotos por segundo procesa cada uno: 1000 dividido entre los milisegundos. En la prueba, nano a 640 da 22.

Falta sumar lo que ocurre fuera de la red: leer la foto, hacer el letterbox y limpiar repetidas. Lo mides completo en la semana 13.

## Paso 4: Guardar tu trabajo

```bash
cd ~/code/vision
git add latency.py
git commit -m "feat: measure network latency"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] Medí dos veces y los resultados se parecen
- [ ] Explico por qué se descartan las primeras pasadas
- [ ] Sé cuántas fotos por segundo procesa nano en mi equipo

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| El p95 es más del doble de la mediana | Otro programa usa el procesador | Ciérralo y repite |
| En un portátil, cada ejecución es más lenta | Está con batería o muy caliente | Conéctalo y espera unos minutos |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 03 — Un mini-detector](03-un-mini-detector.md) | [Proyecto — Nano contra small](../3-proyecto/README.md) |
