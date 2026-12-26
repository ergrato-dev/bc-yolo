# Práctica 03 — Etiquetar un piloto

> Dieciséis fotos bastan para descubrir qué le falta a tu guía. Mejor ahora que en la foto 79.

**Tiempo estimado**: 1 h

## 🎯 Qué vas a conseguir

- La primera versión de `labeling_guide.md`
- Un proyecto de Label Studio con tus clases
- Las fotos del piloto etiquetadas y exportadas

## 📋 Antes de empezar

Lee [Etiquetar con una guía](../1-teoria/04-etiquetar-con-una-guia.md). Levanta Label Studio:

```bash
cd ~/code/vision/labeling
docker compose up -d
```

## Paso 1: Escribir la guía

**Por qué**: las reglas se deciden antes de dibujar. Copia la plantilla:

```bash
cd ~/code/vision
cp ~/code/bc-yolo/bootcamp/week-05-captura_privacidad_y_etiquetado/3-proyecto/starter/labeling_guide.md .
```

Completa la tabla de clases y los casos dudosos. Deja la sección **Consistencia** para la práctica 04.

## Paso 2: Elegir las fotos del piloto

**Por qué**: deben salir de todas las sesiones, no de la primera. Este programa copia una de cada cinco:

```bash
cd ~/code/vision
uv run python -c "
import shutil
from pathlib import Path
Path('photos/pilot').mkdir(exist_ok=True)
for path in sorted(Path('photos/clean').glob('*.jpg'))[::5]:
    shutil.copy(path, 'photos/pilot')
"
ls photos/pilot | wc -l
# 16
```

`[::5]` recorre la lista de cinco en cinco.

## Paso 3: Generar la configuración

**Por qué**: si escribes las clases a mano, un error de tecleo crea una clase nueva. Crea `label_config.py`:

```python
"""Imprime la configuración de Label Studio con las clases de domain.toml."""

from xml.sax.saxutils import quoteattr

from classifier import read_classes

COLORS = ["#58a6ff", "#d29922", "#3fb950", "#f85149", "#bc8cff"]

print("<View>")
print('  <Image name="image" value="$image" zoom="true"/>')
print('  <RectangleLabels name="label" toName="image" canRotate="false">')
for name, color in zip(read_classes(), COLORS):
    print(f'    <Label value={quoteattr(name)} background="{color}"/>')
print("  </RectangleLabels>")
print("</View>")
```

La configuración usa XML, un formato de texto con etiquetas entre `<` y `>`. `quoteattr` pone las comillas y protege los
caracteres especiales. `canRotate="false"` impide girar cajas: el formato YOLO de esta semana no guarda el giro.

```bash
cd ~/code/vision
uv run python label_config.py
# <View>
#   <Image name="image" value="$image" zoom="true"/>
#   <RectangleLabels name="label" toName="image" canRotate="false">
#     <Label value="cinta métrica" background="#58a6ff"/>
#     <Label value="cuaderno" background="#d29922"/>
#     <Label value="taza" background="#3fb950"/>
#   </RectangleLabels>
# </View>
```

**Verifica** que aparezcan todas tus clases y copia la salida completa.

## Paso 4: Crear el proyecto

En `http://localhost:8080`:

1. Pulsa **Create Project**.
2. En **Project Name**, escribe `vision-pilot`.
3. En **Data Import**, pulsa **Upload Files** y elige todas las fotos de `photos/pilot`. En Windows, escribe esta ruta
   en la barra de la ventana: `\\wsl.localhost\Ubuntu-24.04\home`. Entra a tu usuario y luego a
   `code\vision\photos\pilot`. Espera a que diga **16 files uploaded**.
4. En **Labeling Setup**, elige **Custom template**. En la pestaña **Code**, borra lo que haya y pega tu configuración.
   La vista previa muestra tus clases.
5. Pulsa **Save**.

**Verifica**: la tabla del proyecto dice **Tasks: 16 / 16** en la parte inferior. Cada tarea es una foto.

## Paso 5: Etiquetar

Pulsa **Label All Tasks**. En cada foto:

1. Pulsa el número de la clase en el teclado: `1`, `2`, `3`. Aparece junto a cada nombre.
2. Arrastra desde una esquina del objeto hasta la opuesta.
3. Si quedó mal, selecciona la caja y mueve sus bordes, o bórrala con la tecla **Backspace**.
4. Repite con **todos** los objetos y pulsa **Submit**. Pasa a la siguiente foto.

- **Si la foto no tiene objetos, pulsa Submit sin dibujar nada.** No uses **Skip**: la foto quedaría fuera de la
  exportación, como si no la hubieras revisado.
- Para ver un borde pequeño, usa la lupa de la derecha.
- Cuando dudes, escribe el caso en la guía y decide ahí. Si la regla cambia, corrige las fotos anteriores.

**Verifica**: al volver al proyecto, la parte inferior dice **Submitted annotations: 16**.

## Paso 6: Exportar

1. En la tabla del proyecto, pulsa **Export**.
2. Elige **YOLO**. No necesitas **YOLO with Images**: ya tienes las fotos.
3. Pulsa **Export**. Se descarga un archivo `project-...zip`.

Copia el archivo a `photos/export` con el nombre `pilot.zip`. En Windows, este comando abre la carpeta:

```bash
cd ~/code/vision
mkdir -p photos/export
explorer.exe photos\\export
```

Descomprímelo:

```bash
cd ~/code/vision
uv run python -m zipfile -e photos/export/pilot.zip photos/export/pilot
ls photos/export/pilot
# classes.txt
# images
# labels
# notes.json
ls photos/export/pilot/labels | wc -l
# 16
```

Si son menos de 16, quedaron fotos sin **Submit**.

## Paso 7: Guardar tu trabajo

```bash
cd ~/code/vision
git add label_config.py labeling_guide.md
git commit -m "feat: add labeling guide and Label Studio config"
git status --short
```

La última orden no imprime nada: las fotos y la exportación están en `photos/`, que git ignora.

## ✅ Resultado

- [ ] La guía define cada clase y los casos dudosos
- [ ] Hay 16 archivos en `photos/export/pilot/labels`
- [ ] Agregué al menos una regla que descubrí etiquetando, o sé que no hizo falta

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| Al arrastrar no se dibuja nada | No hay una clase seleccionada | Pulsa su número antes de arrastrar |
| Las fotos aparecen como texto | Guardaste sin configuración | **Settings > Labeling Interface > Code**, pega y guarda |
| Dos **Submit** en la misma foto | Quedaron dos anotaciones | Abre la foto y borra una |
| `explorer.exe: command not found` | No usas Windows | Abre la carpeta con tu explorador de archivos |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 02 — Label Studio en Docker](02-label-studio-en-docker.md) | [Práctica 04 — Leer y comparar etiquetas](04-leer-y-comparar-etiquetas.md) |
