# Práctica 02 — Comparar puntos de partida

> Cinco entrenamientos pequeños y una sola diferencia en cada uno. Así se aprende a leer curvas.

**Tiempo estimado**: 1 h 15 min, con unos 15 min de espera en total

## 🎯 Qué vas a conseguir

- La prueba, con tus fotos, de cuánto ayuda partir de `yolo26n.pt`
- `curves.py`, que resume cualquier entrenamiento en una línea
- Un ejemplo real de cada problema de la teoría 03

## 📋 Antes de empezar

Termina la [práctica 01](01-ensayar-antes-de-entrenar.md) y lee
[Leer las curvas de un detector](../1-teoria/03-leer-las-curvas-de-un-detector.md).

Las salidas de esta práctica son de un dataset de prueba hecho con dibujos: 50 de train y 20 de val. Tus números serán
distintos, casi siempre más bajos.

## Paso 1: Tres puntos de partida

**Por qué**: la teoría dice que empezar de cero no sirve con pocas fotos. Compruébalo con las tuyas.

Escribe primero tu predicción: ordena `pretrained`, `frozen` y `scratch` de mejor a peor. Después ejecuta:

```bash
cd ~/code/vision
for name in pretrained frozen scratch; do uv run python try_train.py $name; done
```

Cada uno tarda entre 1 y 5 minutos. `for ... do ... done` repite la orden con cada nombre.

## Paso 2: Resumir las curvas

**Por qué**: `results.csv` tiene 15 columnas y una fila por época. Para comparar bastan el comienzo, el final y la mejor nota.
Crea `curves.py`:

```python
"""Resume los entrenamientos de runs/try, uno por línea.

Uso:
    uv run python curves.py pretrained frozen scratch
"""

import csv
import sys
from pathlib import Path

if len(sys.argv) < 2:
    raise SystemExit("Uso: curves.py NOMBRE [NOMBRE ...]")
for name in sys.argv[1:]:
    path = Path("runs/try") / name / "results.csv"
    if not path.is_file():
        raise SystemExit(f"No existe {path}: ejecuta try_train.py {name}")
    with open(path, encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    train = [float(row["train/cls_loss"]) for row in rows]
    val = [float(row["val/cls_loss"]) for row in rows]
    score = [float(row["metrics/mAP50-95(B)"]) for row in rows]
    best = max(range(len(rows)), key=score.__getitem__)
    print(
        f"{name:<10} train {train[0]:.2f} a {train[-1]:.2f}  val {val[0]:.2f} a {val[-1]:.2f}"
        f"  mejor mAP50-95 {score[best]:.3f} (época {best + 1})"
    )
```

`max(range(len(rows)), key=score.__getitem__)` devuelve la **posición** de la mayor nota, no la nota.

```bash
cd ~/code/vision
uv run python curves.py pretrained frozen scratch
# pretrained train 4.51 a 0.88  val 3.86 a 0.65  mejor mAP50-95 0.915 (época 26)
# frozen     train 4.51 a 1.15  val 3.76 a 0.98  mejor mAP50-95 0.912 (época 15)
# scratch    train 4.92 a 3.44  val 5.09 a 4.63  mejor mAP50-95 0.002 (época 30)
```

**Verifica** y anota:

- ¿Acertaste el orden?
- `scratch` sí baja su pérdida, pero su nota casi no se mueve. Está aprendiendo, muy despacio.
- `frozen` y `pretrained` quedan cerca. Una diferencia de 0,003 no permite elegir uno.

## Paso 3: Ver lo que ve cada modelo

**Por qué**: una nota no muestra qué falla.

```bash
cd ~/code/vision
explorer.exe runs\\try         # Windows con WSL2
xdg-open runs/try             # Linux con escritorio
```

En `pretrained` y en `scratch`, compara `val_batch0_labels.jpg` (tus etiquetas) con `val_batch0_pred.jpg` (las
predicciones). Abre también `results.svg` con el navegador. Busca un objeto que `pretrained` no vio y piensa por qué.

## Paso 4: Una sola sesión de fotos

**Por qué**: `few` entrena con el 16 % de las fotos, las primeras en orden alfabético: casi siempre una sola sesión. Son
tan pocas que caben en un lote, así que cada época tiene un paso en lugar de cuatro. Para que la comparación sea justa
recibe 120 épocas: **los mismos 120 pasos** que `pretrained`.

```bash
cd ~/code/vision
uv run python try_train.py few
uv run python curves.py pretrained few
# pretrained train 4.51 a 0.88  val 3.86 a 0.65  mejor mAP50-95 0.915 (época 26)
# few        train 4.49 a 0.95  val 3.83 a 0.87  mejor mAP50-95 0.894 (época 113)
```

En la prueba, 8 dibujos bastaron para llegar casi a lo mismo. Es un resultado engañoso: los dibujos de todas las sesiones
son iguales salvo por el color del fondo, así que ver una equivale a verlas todas.

**Con tus fotos** la distancia entre los dos números mide cuánta variedad aportan las demás sesiones. Si es muy pequeña,
tus sesiones se parecen demasiado: anótalo, porque es un problema del dataset y no del modelo.

> En `few`, las columnas de val repiten el mismo valor cuatro épocas seguidas. No es un error: Ultralytics junta cuatro
> lotes de 16 antes de ajustar los pesos, y aquí cada época tiene uno solo.

## Paso 5: Una tasa demasiado alta

```bash
cd ~/code/vision
uv run python try_train.py high_rate
uv run python curves.py pretrained high_rate
# pretrained train 4.51 a 0.88  val 3.86 a 0.65  mejor mAP50-95 0.915 (época 26)
# high_rate  train 4.42 a 4.54  val 4.92 a 0.03  mejor mAP50-95 0.017 (época 1)
```

Mira bien `high_rate`: su pérdida en val **terminó en 0,03, la mejor de todas**, y su nota es casi 0. Los pesos se dañaron
en las primeras épocas y el modelo ya no detecta nada. Si solo hubieras mirado esa pérdida, habrías elegido el peor
modelo.

## Paso 6: Escribir tu tabla

En un archivo aparte, o en papel, completa una fila por variante. La usas en el informe del proyecto.

| Variante | Qué cambia | Qué pasó | Cómo se reconoce |
|---|---|---|---|
| `scratch` | Pesos al azar | | |
| `few` | Una sesión | | |
| `high_rate` | Tasa de 0,5 | | |

## Paso 7: Guardar tu trabajo

```bash
cd ~/code/vision
git add curves.py
git commit -m "feat: summarize training curves"
git status --short
```

La última orden no imprime nada.

## ✅ Resultado

- [ ] `pretrained` supera a `scratch` con mis fotos
- [ ] Sé cuánto pierdo al entrenar con una sola sesión
- [ ] Explico por qué una pérdida baja no garantiza un buen modelo

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `No existe runs/try/.../results.csv` | Falta entrenar esa variante | Ejecuta `try_train.py` con ese nombre |
| `pretrained` también queda cerca de 0 | Etiquetas corridas, u objetos diminutos a 320 | Mira `train_batch0.jpg`. Si están bien, cambia `imgsz` a 640 |
| `few` supera a `pretrained` | Con pocas fotos de val, el azar pesa mucho | Mira cuántos objetos tiene val antes de sacar conclusiones |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 01 — Ensayar antes de entrenar](01-ensayar-antes-de-entrenar.md) | [Práctica 03 — Cortar y reanudar](03-cortar-y-reanudar.md) |
