# Proyecto — Nano contra small

> Un modelo cuatro veces más grande no es cuatro veces mejor. Mide cuánto ganas, cuánto cuesta y decide.

**Tiempo estimado**: 3 h 15 min

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Entrenar small en las mismas condiciones que tu modelo v1 y escribir `compare.py`, un programa que reúne notas, errores y velocidad
de los dos y recomienda uno según lo que necesita tu dominio.

## 📦 Qué añade esta semana

| Archivo | Qué es | Quién lo usa después |
|---|---|---|
| `architecture.py` y `latency.py` | Tamaño y velocidad de una red | `compare.py`. Semana 13: medir ONNX |
| `assignment.py` y `mini_detector.py` | Un detector completo escrito por ti | Consulta |
| `train.py` con `--base` | Entrena desde cualquier modelo | Semana 09: experimentos |
| `compare.py` y `comparison.json` | La comparación y la recomendación | Semana 09: elegir qué modelo mejorar |
| `model_report.md` | Tu decisión, con razones | Semana 13: decidir qué optimizar |

## ✅ Requisitos verificables

- assignment.py pasa sus pruebas
- El mini-detector entrenado encuentra figuras que nunca vio
- train.py acepta --base
- compare.py no tiene TODO pendientes
- find_differences encuentra otro dataset y otras opciones
- compare_missed cuenta omitidos comunes, recuperados y nuevos
- choose respeta el tiempo y exige la ganancia mínima
- El modelo small partió de yolo26s, con el dataset y las opciones de v1
- models/small.pt es el archivo que registra model_small.json
- Las métricas de los dos modelos usan los mismos costos y las mismas fotos
- comparison.json corresponde a tus modelos actuales
- Git guarda los registros y el informe, no los pesos
- model_report.md no tiene ningún PENDIENTE

## 🚦 Paso a paso

### Paso 1: Copiar los archivos iniciales

```bash
cd ~/code/vision
STARTER=~/code/bc-yolo/bootcamp/week-08-arquitectura_de_yolo/3-proyecto/starter
cp "$STARTER/compare.py" "$STARTER/model_report.md" .
```

Necesitas `architecture.py`, `latency.py` y `models/yolo26s.pt` de las prácticas.

### Paso 2: Completar el código

En orden, borrando cada `raise NotImplementedError`:

| TODO | Función | Te ayuda |
|:--:|---|---|
| 1 | `find_differences` | `first["settings"]` es un diccionario: recorre sus nombres y compara los valores |
| 2 | `compare_missed` | Con conjuntos, `a & b` son los comunes y `a - b`, los que solo están en `a` |
| 3 | `choose` | `sorted(..., key=lambda name: models[name]["ms"])` los ordena del más rápido al más lento |

Pruébalos sin modelos:

```bash
cd ~/code/vision
uv run python -c "
from compare import choose, compare_missed, find_differences
a = {'dataset': {'sha256': 'x'}, 'settings': {'epochs': 50, 'imgsz': 640}}
b = {'dataset': {'sha256': 'x'}, 'settings': {'epochs': 100, 'imgsz': 640}}
print(find_differences(a, a), find_differences(a, b))
cup = {'photo': 'a.jpg', 'kind': 'omitido', 'box': [0, 0, 9, 9]}
tape = {'photo': 'b.jpg', 'kind': 'omitido', 'box': [0, 0, 9, 9]}
print(compare_missed([cup, tape], [cup]))
models = {'nano': {'ms': 50, 'map50_95': 0.60}, 'small': {'ms': 120, 'map50_95': 0.66}}
print(choose(models, 200, 0.02), choose(models, 200, 0.10), choose(models, 100, 0.02), choose(models, 10, 0.02))
"
# [] ['epochs']
# {'both': 1, 'recovered': 1, 'new': 0}
# small nano nano None
```

### Paso 3: Entrenar small

**Por qué con las mismas opciones**: si cambias el modelo y también las épocas, no sabrás a cuál se debe la diferencia.

Primero, `train.py` necesita aceptar otro punto de partida. Agrega esta línea encima de la de `--data`:

```python
    parser.add_argument("--base", type=Path, default=BASE, help="pesos de partida")
```

Y cambia `BASE` por `args.base` en los otros lugares donde se usa: `YOLO(BASE)` en `train`, y `BASE.name` y `file_hash(BASE)` en
`write_record`. Sin `--base`, el programa hace lo mismo que antes.

Pruébalo corto, en tu equipo, antes de subir nada:

```bash
cd ~/code/vision
uv run python train.py --name test --base models/yolo26s.pt --epochs 1 --imgsz 320 | tail -n 1
grep '"file"' runs/test/model.json
#     "file": "yolo26s.pt",
rm -r runs/test
```

Arma de nuevo el paquete y reemplaza el de Drive:

```bash
cd ~/code/vision
rm -f output/vision-v1.zip
uv run python -m zipfile -c output/vision-v1.zip *.py domain.toml dataset_v1.json datasets colab
```

En Colab abre tu cuaderno de la semana 06 y ejecuta las celdas 1, 2 y 3. Después agrega una celda de código con esto:

```bash
%%bash
set -e
cd /content/vision
curl -fsSL https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26s.pt -o models/yolo26s.pt
echo "646f8bc3fe0a656803d95c294f7852321748cb29d13466a1af8862e2db384a1b  models/yolo26s.pt" | sha256sum --check
/content/bin/uv run --project colab python train.py --name small --data v1 --base models/yolo26s.pt --project /content/drive/MyDrive/vision/runs
cd /content/drive/MyDrive/vision/runs
python3 -m zipfile -c ../model-small.zip small
```

Si se corta, ejecuta otra vez las celdas 1, 2 y 3 y esta: el entrenamiento continúa donde iba. Al terminar, descarga
`model-small.zip` de la carpeta `vision` de Drive, cópialo a `~/code/vision/output` y desconecta el entorno.

> **¿Entrenaste v1 en tu equipo?** Haz lo mismo con small, con las mismas opciones que usaste. Por ejemplo:
> `cd ~/code/vision && uv run python train.py --name small --base models/yolo26s.pt --epochs 50 --imgsz 320`. En la prueba tardó
> 5 minutos con 50 dibujos.

Si viene de Colab, descomprime primero. Después, en los dos casos, copia los pesos y el registro:

```bash
cd ~/code/vision
uv run python -m zipfile -e output/model-small.zip runs   # solo si viene de Colab
cp runs/small/weights/best.pt models/small.pt
cp runs/small/model.json model_small.json
```

### Paso 4: Evaluar small

Usa **los mismos costos** de la semana 07. Están en `metrics_v1.json`, en `costs`. Cambia el 1 y el 3 por los tuyos:

```bash
cd ~/code/vision
uv run python evaluate.py --model models/small.pt --data v1 --name small --cost-false 1 --cost-missed 3
uv run python evaluate.py --model models/small.pt --data hard --name small_hard --cost-false 1 --cost-missed 3
```

### Paso 5: Comparar

Decide **antes** de mirar los números:

- `--max-ms`: cuántos milisegundos por imagen aceptas. Si tu sistema mira un video a 10 fotos por segundo, son 100. Si revisa una foto
  cada minuto, pueden ser 2000.
- `--min-gain`: cuánto mAP50-95 debe ganar small para justificar su costo.

```bash
cd ~/code/vision
uv run python compare.py --max-ms 100 --min-gain 0.02
# nano     2.5 M    15.6 ms  mAP50-95 0.989  difíciles 0.976  omitidos 1  falsos 0
# small   10.0 M    29.8 ms  mAP50-95 1.000  difíciles 0.785  omitidos 6  falsos 2
# omitidos en difíciles: 1 comunes, 0 recuperados, 5 nuevos
# elección: nano
```

Es el resultado real de la prueba, con dibujos, 50 épocas y entrada de 320. Mira lo que pasó: en `v1` small gana por 0,011. En las
fotos oscuras **pierde por mucho**. Si solo miras la primera nota, eliges el modelo que falla cuando cae la luz.

**Y tampoco es definitivo.** Con otra semilla, small sacó 0,993 en las difíciles y nano, 0,936: lo contrario. Es la tabla de la
[teoría 05](../1-teoria/05-nano-o-small.md). Con un solo entrenamiento de cada uno, tu informe dice "en esta prueba", no "siempre".

El programa decide con la nota de `v1` y el tiempo. No sabe si tu sistema trabaja de noche: eso lo pones tú en el informe, y puedes
elegir distinto si lo explicas.

### Paso 6: Escribir el informe

Completa `model_report.md`. Los números están en `comparison.json`. Para comparar los errores, abre `output/errors/hard` y
`output/errors/small_hard`.

### Paso 7: Comprobar y guardar

```bash
cd ~/code/vision
git add train.py compare.py comparison.json model_small.json metrics_small.json metrics_small_hard.json model_report.md
git commit -m "feat: compare nano and small models"
git status --short
```

La última orden no imprime nada.

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 08
# ...
# 13/13 comprobaciones superadas.
```

## 🎨 Criterios de calidad

- El tiempo máximo sale de una situación de tu dominio, no de lo que tarda tu modelo.
- El informe compara fotos concretas, no solo promedios.
- Dices qué no puedes afirmar con un solo entrenamiento.

## 💡 Adaptación a tu dominio

| Si en tu dominio... | Entonces |
|---|---|
| Hay tiempo de sobra por foto | Pide una ganancia mínima baja. El costo de small casi no te afecta |
| El sistema va en un equipo pequeño | Mide la velocidad **en ese equipo**, no en el tuyo |
| Trabaja con poca luz | Da más peso a la columna de fotos difíciles que a la de `v1` |
| Los objetos son pequeños | Compara también nano a 640 con small a 320: a veces rinde más la resolución |

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `No se pueden comparar: cambia ...` | Entrenaste con otras opciones o con otro dataset | Repite small con las de `model_v1.json` |
| `no son del mismo modelo` | Volviste a entrenar y no a evaluar | Repite el paso 4 |
| `ninguno cumple el tiempo` | `--max-ms` muy bajo para tu equipo | Revisa si ese límite es real. Si lo es, baja `imgsz` o espera a la semana 13 |
| `CUDA out of memory` con small | Necesita más memoria que nano | Entrena los dos con `--batch 8` y evalúa de nuevo los dos |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 04 — Medir la velocidad](../2-practicas/04-medir-la-velocidad.md) | [Rúbrica de evaluación — Semana 08](../rubrica-evaluacion.md) |
