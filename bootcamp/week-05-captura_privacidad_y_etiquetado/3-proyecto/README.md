# Proyecto — Dataset v1

> Tus fotos y tus cajas se convierten en un dataset que cualquiera puede reconstruir y nadie puede cambiar sin que se
> note.

**Tiempo estimado**: 3 h

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Un programa, `dataset.py`, que toma las fotos limpias y la exportación de Label Studio, revisa que no falte nada y
construye `datasets/v1` con train, val y test sin fuga de datos.

## 📦 Qué añade esta semana

| Archivo | Qué es | Quién lo usa después |
|---|---|---|
| `datasets/v1/` | Fotos, etiquetas y `data.yaml` | Semana 06: entrenamiento |
| `dataset.py` | Construye cualquier versión | Semana 10: dataset v2 |
| `dataset_v1.json` | Reparto, cantidades y huella | Semana 06: saber con qué se entrenó |
| `labeling_guide.md` | Las reglas para etiquetar | Semana 10: etiquetar las fotos nuevas |
| `dataset_report.md` | Qué le falta al dataset | Semana 07: análisis de errores |

## ✅ Requisitos verificables

- Hay al menos 80 fotos limpias, de 8 sesiones o más
- Ninguna foto limpia conserva metadatos ni pasa de 1600 píxeles
- Label Studio solo acepta conexiones de tu equipo
- Git ignora las claves, las fotos y los datasets
- La configuración de etiquetado tiene todas las clases de domain.toml
- Dos etiquetados de 16 fotos o más coinciden con un IoU medio de al menos 0,7
- dataset.py no tiene TODO pendientes
- count_sessions y split_sessions reparten sesiones completas y repiten el resultado
- find_problems encuentra los cuatro problemas y acepta lo correcto
- to_label_text usa el número de la clase en tu lista
- dataset_v1.json corresponde a los archivos de datasets/v1
- Cada foto limpia está en una sola parte, con su etiqueta, y ninguna sesión se repite
- Cada clase tiene al menos 20 cajas y aparece en las tres partes
- Ultralytics abre data.yaml con tus clases en orden
- labeling_guide.md describe cada clase y no tiene ningún PENDIENTE
- dataset_report.md no tiene ningún PENDIENTE

## 🚦 Paso a paso

### Paso 1: Copiar los archivos iniciales

```bash
cd ~/code/vision
STARTER=~/code/bc-yolo/bootcamp/week-05-captura_privacidad_y_etiquetado/3-proyecto/starter
cp "$STARTER/dataset.py" "$STARTER/dataset_report.md" .
```

No copies de nuevo `labeling_guide.md`: perderías la tuya. `dataset.py` reutiliza `read_classes` de `classifier.py`,
`find_images` de `detect.py` y `read_export` de `yolo_export.py`.

### Paso 2: Completar el código

En orden, borrando cada `raise NotImplementedError`:

| TODO | Función | Te ayuda |
|:--:|---|---|
| 1 | `count_sessions` | `Counter`, como en la semana 03. `dict(...)` lo convierte en diccionario |
| 2 | `split_sessions` | Lleva la cuenta de fotos por parte en un `Counter` y compárala **antes** de asignar cada sesión |
| 3 | `find_problems` | Reúne los mensajes en una lista. No te detengas en el primero: quien corrige quiere verlos todos |
| 4 | `to_label_text` | `classes.index(nombre)` da el número. `f"{valor:.6f}"` escribe 6 decimales |
| 5 | Ciclo de `build` | `Path(name).with_suffix(".txt")` cambia la extensión |

**¿Por qué ordenar antes de mezclar?** La mezcla depende del orden inicial. Si otra máquina lista las carpetas en otro
orden, la misma semilla daría otro reparto.

Prueba los TODO 1 y 2 sin fotos:

```bash
cd ~/code/vision
uv run python -c "
from dataset import split_sessions
print(split_sessions({'a': 10, 'b': 10, 'c': 10, 'd': 10}, seed=0))
"
# {'c': 'test', 'a': 'val', 'b': 'train', 'd': 'train'}
```

### Paso 3: Etiquetar las 80 fotos

La guía ya está probada. En Label Studio crea el proyecto `vision-v1` con **todas** las fotos de `photos/clean` y la
misma configuración de la práctica 03. Etiqueta en tandas de 20 minutos: el cansancio produce cajas flojas.

- Label Studio acepta hasta 100 archivos por carga. Si tienes más, súbelos en dos partes con **Import**.
- Las fotos sin objetos también llevan **Submit**.
- Al terminar, la parte inferior del proyecto dice **Submitted annotations: 80**.

Exporta en formato **YOLO**, guarda el archivo como `photos/export/v1.zip` y descomprímelo:

```bash
cd ~/code/vision
uv run python -m zipfile -e photos/export/v1.zip photos/export/v1
uv run python draw_labels.py photos/export/v1 | tail -n 1
# 80 fotos, {'cuaderno': 45, 'cinta métrica': 49, 'taza': 49}
```

Mira todas las imágenes de `output/labels`. Si corriges algo en Label Studio, borra la exportación anterior antes de
descomprimir la nueva, para no mezclar archivos:

```bash
cd ~/code/vision
rm -r photos/export/v1
```

### Paso 4: Construir el dataset

```bash
cd ~/code/vision
uv run python dataset.py photos/export/v1 --version v1 --seed 0
# train  50 fotos  {'cinta métrica': 27, 'cuaderno': 32, 'taza': 33}
# val    20 fotos  {'cinta métrica': 16, 'cuaderno': 7, 'taza': 14}
# test   10 fotos  {'cinta métrica': 6, 'cuaderno': 6, 'taza': 2}
# huella: 26d89fef31ef
```

Tus números y tu huella son distintos. Lo que debe cumplirse:

- Si falta etiquetar una foto, el programa la nombra y no construye nada. Pruébalo con el piloto, que solo tiene 16:

```bash
cd ~/code/vision
uv run python dataset.py photos/export/pilot 2>&1 | head -n 3
# cocina_dia__02.jpg: falta etiquetarla
# cocina_dia__03.jpg: falta etiquetarla
# cocina_dia__04.jpg: falta etiquetarla
```

- Al repetir el comando con la misma semilla sale **la misma huella**. Con `--seed 1` cambia. Termina con la semilla que
  vas a conservar.
- Si dice que a una parte le falta una clase, prueba otra semilla. Hazlo ahora: después de entrenar, la semilla no
  se toca.

### Paso 5: Escribir el informe

Abre `dataset_v1.json` y completa `dataset_report.md`:

- **Contenido**: qué sesiones quedaron en cada parte, con sus cantidades.
- **Qué le falta**: compara con los fallos que anotaste en las semanas 01 y 03. ¿Las fotos nuevas cubren esos casos?
- **Privacidad**: qué descartaste, dónde hay copias y cuándo las eliminas. Recuerda el volumen de Docker.

### Paso 6: Comprobar y guardar

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 05
# ...
# 16/16 comprobaciones superadas.
```

```bash
cd ~/code/vision
git add dataset.py dataset_v1.json dataset_report.md labeling_guide.md
git commit -m "feat: build dataset v1"
git status --short
```

La última orden no imprime nada. Detén Label Studio cuando no lo uses:

```bash
cd ~/code/vision/labeling
docker compose stop
```

Conserva `photos/export/v1.zip`: con las fotos crudas y ese archivo puedes reconstruir todo.

## 🎨 Criterios de calidad

- Los mensajes de `find_problems` dicen qué foto falla y por qué.
- Las sesiones de val y test son distintas de verdad, no la misma mesa con otro nombre.
- El informe nombra una debilidad concreta del dataset.

## 💡 Adaptación a tu dominio

| Si en tu dominio... | Entonces |
|---|---|
| Los objetos son muy pequeños | Fotografía más cerca y anota la distancia: en la semana 10 tratas ese caso |
| Los objetos van amontonados | Toma varias fotos de pilas y escribe la regla en la guía |
| Una clase es escasa | Lleva el mismo objeto a todas las sesiones y consigue otros ejemplares |
| Solo hay un lugar posible | Cambia la hora, la luz y el orden de los objetos en cada sesión |

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `falta etiquetarla` en pocas fotos | Usaste **Skip** o no pulsaste **Submit** | Complétalas en Label Studio y exporta de nuevo |
| `tiene etiquetas, pero no está en photos/clean` | Borraste la foto después de subirla | Bórrala también en Label Studio y exporta de nuevo |
| `caja imposible` | Una caja se dibujó con un clic, sin área | Bórrala en Label Studio |
| La huella cambia sin tocar nada | Mezclaste sin ordenar antes | TODO 2: `sorted(counts)` |
| train queda vacío | Una sesión tiene casi todas las fotos | Reparte las fotos en sesiones parecidas |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 04 — Leer y comparar etiquetas](../2-practicas/04-leer-y-comparar-etiquetas.md) | [Rúbrica de evaluación — Semana 05](../rubrica-evaluacion.md) |
