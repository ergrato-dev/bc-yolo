# Proyecto — Clasificador de recortes

> Tu detector no conoce algunos objetos de tu dominio. Hoy entrenas el primer modelo que sí los nombra,
> aunque todavía no sepa dónde están.

**Tiempo estimado**: 2 h 30 min

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Un programa, `classifier.py`, que aprende a distinguir las clases de tu `domain.toml` a partir de
recortes y guarda el modelo de la mejor época.

Un **recorte** (*crop*) es una foto en la que un solo objeto ocupa casi todo el espacio.

## 📦 Qué añade esta semana

| Archivo | Qué es | Quién lo usa después |
|---|---|---|
| `photos/crops/` | Recortes separados en train y val | Semana 04: los mismos datos con una CNN |
| `classifier.py` | Entrena y clasifica | Semana 06: comparación con *transfer learning* |
| `output/classifier.json` | Línea base, mejor época e historial | Semana 04: comparación |
| `classifier_report.md` | Lectura de las curvas y de los fallos | Semana 05: qué datos faltan |

## ✅ Requisitos verificables

- Las pruebas de neuron.py pasan
- El modelo de figuras acierta al menos el 90 % en validación
- Cada clase de domain.toml tiene al menos 15 recortes en train y 5 en val
- Ningún recorte está a la vez en train y en val
- classifier.py no tiene TODO pendientes
- classifier.py entrena sin errores
- La pérdida de entrenamiento baja y la mejor época es la de menor pérdida de validación
- El modelo guardado es el de la mejor época
- predict devuelve una probabilidad por clase, de mayor a menor, y suman 1
- classifier.py explica el error si el recorte no existe
- classifier_report.md no tiene ningún PENDIENTE

## 🚦 Paso a paso

### Paso 1: Copiar los archivos iniciales

```bash
cd ~/code/vision
STARTER=~/code/bc-yolo/bootcamp/week-03-redes_neuronales_con_pytorch/3-proyecto/starter
cp "$STARTER/classifier.py" "$STARTER/classifier_report.md" .
```

`classifier.py` reutiliza `find_images` de `detect.py`, `letterbox` de `geometry.py` y la red de
`shapes.py`: los cuatro deben estar en la misma carpeta. La lectura de argumentos y de carpetas ya está
hecha.

### Paso 2: Reunir los recortes

Este programa crea las carpetas con los nombres exactos de tu ficha:

```bash
cd ~/code/vision
uv run python -c "
import tomllib
from pathlib import Path
for item in tomllib.loads(Path('domain.toml').read_text(encoding='utf-8'))['classes']:
    for split in ('train', 'val'):
        Path('photos/crops', split, item['name']).mkdir(parents=True, exist_ok=True)
"
ls photos/crops/train
```

Debe listar una carpeta por clase. Toma **al menos 15 fotos de entrenamiento y 5 de validación por
clase**:

- Un solo objeto por foto, que ocupe casi todo el encuadre. Si queda pequeño, recórtalo con el editor
  de tu celular.
- En JPG o PNG, sin personas, placas ni documentos, y con la ubicación desactivada.
- Cambia el ángulo, la distancia y el ejemplar. Quince fotos casi iguales valen por una.
- **Toma las de validación en otro lugar o en otro momento.** Si salen de la misma tanda, tendrás fuga de
  datos y una exactitud falsa.
- Usa los mismos fondos para todas las clases. Si las tazas siempre están sobre madera y las cucharas
  sobre tela, la red aprenderá la mesa.

En Windows, este comando abre la carpeta para que arrastres las fotos:

```bash
cd ~/code/vision
explorer.exe photos\\crops
```

**Verifica** la cantidad por carpeta y que git las ignora:

```bash
cd ~/code/vision
for folder in photos/crops/*/*/; do echo "$folder $(ls "$folder" | wc -l)"; done
git check-ignore photos/crops
# photos/crops
```

### Paso 3: Completar classifier.py

Complétalo en orden y borra cada `raise NotImplementedError`:

| TODO | Función | Te ayuda |
|:--:|---|---|
| 1 | `crop_to_tensor` | `letterbox` devuelve tres valores y aquí solo necesitas el primero. El resto está en `load_split` de la práctica 03 |
| 2 | `majority_accuracy` | `Counter(lista).most_common(1)` devuelve `[(valor, cantidad)]` |
| 3 | Ciclo de `train` | `fit` de la práctica 03. `best` empieza en `None`: la primera época siempre se guarda |
| 4 | `predict` | Práctica 03, paso 4. Ordena con `sorted` y `reverse=True` |

Con los TODO 1 a 3 ya puedes entrenar:

```bash
cd ~/code/vision
uv run python classifier.py train
# recortes: 48 de entrenamiento y 18 de validación
# responder siempre lo mismo: exactitud 0.33
# mejor época: 31, exactitud 0.72
```

Con el TODO 4, clasifica un recorte. Cambia la ruta por uno tuyo:

```bash
cd ~/code/vision
uv run python classifier.py predict photos/crops/val/circulo/00.jpg
# cuadrado: 0.796
# circulo: 0.196
# triangulo: 0.008
```

Estas salidas son de una prueba con 22 figuras por clase de la práctica 03. El recorte es un círculo y la
red respondió "cuadrado" con 0,796: es el tipo de fallo que va en tu informe. Tus números dependen de
tus fotos.

Si la pérdida no baja, prueba otra tasa: `uv run python classifier.py train --rate 0.005`. Cambia una
sola cosa cada vez y anota el resultado.

### Paso 4: Escribir el informe

Abre `output/classifier.json` y completa `classifier_report.md`:

- **Qué dicen las curvas**: compara `train_loss` y `val_loss` de la primera época, la mejor y la última.
  ¿Aprende, memoriza o no aprende?
- **Tres recortes de validación**: usa `predict`. Incluye al menos un fallo, si lo hay, y algo observable
  que lo explique.
- **Qué harías**: una acción concreta sobre los datos o el modelo, con su razón.

**Una exactitud baja es una entrega válida.** Con tan pocas fotos y una red que aplana la imagen es lo
esperable. Lo que se evalúa es que la midas bien y la expliques.

### Paso 5: Comprobar y guardar

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 03
# ...
# 11/11 comprobaciones superadas.
```

Este comando vuelve a entrenar tu modelo con los valores por defecto. Si elegiste otra tasa, cambia el
`default` de `--rate` en `classifier.py` para que tu informe coincida.

```bash
cd ~/code/vision
git add classifier.py classifier_report.md
git commit -m "feat: add baseline crop classifier"
git status --short
```

La última orden no imprime nada.

## 🎨 Criterios de calidad

- La validación viene de otra situación, y el informe dice cuál.
- El resultado se compara con la línea base, no se presenta solo.
- No hay código repetido: la red y el ciclo salen de `shapes.py`.
- Los fallos se explican con lo que se ve en el recorte.

## 💡 Adaptación a tu dominio

| Si en tu dominio... | Entonces |
|---|---|
| Las clases se distinguen por el color | Es el caso más fácil: revisa que no sea el fondo lo que las separa |
| Dos clases tienen forma parecida | Fotografíalas en los mismos ángulos y anota cuánto se confunden |
| Tienes un solo ejemplar de un objeto | Cambia fondo, luz y ángulo, y escríbelo en el informe como límite |

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `No hay recortes en photos/crops/...` | La carpeta está vacía o su nombre no coincide con `domain.toml` | Repite el paso 2 |
| `stack expects each tensor to be equal size` | No pasaste el recorte por `letterbox` | Revisa el TODO 1 |
| `mat1 and mat2 shapes cannot be multiplied` en `predict` | Falta la dimensión del lote | Agrega `[None]` |
| Validación perfecta desde el inicio | Fuga de datos o fondos distintos por clase | Repite las fotos de validación en otro lugar |
| `ImportError: cannot import name ... from 'detect'` | `detect.py` está incompleto | Termina el proyecto de la semana 01 |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 04 — Leer las curvas](../2-practicas/04-leer-las-curvas.md) | [Rúbrica de evaluación — Semana 03](../rubrica-evaluacion.md) |
