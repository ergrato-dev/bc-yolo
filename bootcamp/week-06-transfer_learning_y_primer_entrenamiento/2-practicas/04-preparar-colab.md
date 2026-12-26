# Práctica 04 — Preparar Colab

> Llevas a la nube solo lo necesario, con las mismas versiones que tu equipo, y mides cuánto ganas.

**Tiempo estimado**: 1 h

## 🎯 Qué vas a conseguir

- Un paquete con tu proyecto y tu dataset
- Un entorno con GPU en Colab, idéntico en versiones al de tu equipo
- El tiempo del mismo entrenamiento en CPU y en GPU

## 📋 Antes de empezar

Lee [Colab y los cortes](../1-teoria/04-colab-y-los-cortes.md), en especial la sección de privacidad. Necesitas una cuenta
de Google. **Si no tienes permiso para subir tus fotos, sáltate esta práctica** y entrena en tu equipo: el proyecto dice
cómo.

## Paso 1: Copiar el entorno de Colab

**Por qué**: tu `pyproject.toml` instala PyTorch para CPU. La carpeta `colab/` tiene las mismas versiones con la variante
de CUDA y su propio `uv.lock`.

```bash
cd ~/code/vision
cp -r ~/code/bc-yolo/bootcamp/week-06-transfer_learning_y_primer_entrenamiento/3-proyecto/starter/colab .
ls colab
# pyproject.toml  train_colab.ipynb  uv.lock
```

## Paso 2: Armar el paquete

**Por qué**: subir un solo archivo a Drive es mucho más rápido que subir cientos de fotos sueltas.

```bash
cd ~/code/vision
mkdir -p output
uv run python -m zipfile -c output/vision-v1.zip *.py domain.toml dataset_v1.json datasets colab
ls -lh output/vision-v1.zip
uv run python -m zipfile -l output/vision-v1.zip | grep -cE "\.jpg"
# 80
```

El número es la cantidad de fotos de tu dataset. El paquete no lleva `photos/`, las fotos crudas ni las claves de
Label Studio.

Cada vez que cambies `train.py` o el dataset, repite este paso y vuelve a subirlo.

## Paso 3: Subirlo a Drive

1. Abre <https://drive.google.com/> y crea una carpeta llamada exactamente `vision` en **Mi unidad** (*My Drive*).
2. Entra en ella y arrastra `vision-v1.zip`. En Windows, este comando abre la carpeta donde está:

```bash
cd ~/code/vision
explorer.exe output   # Windows con WSL2
xdg-open output       # Linux con escritorio
```

3. No compartas la carpeta.

## Paso 4: Abrir el cuaderno con GPU

1. Abre <https://colab.research.google.com/>. En **Archivo > Subir cuaderno** (*File > Upload notebook*) elige
   `colab/train_colab.ipynb` de tu proyecto.
2. En **Entorno de ejecución > Cambiar tipo de entorno de ejecución** (*Runtime > Change runtime type*) confirma que está
   elegida una GPU.
3. Ejecuta la **celda 1** con el botón ▶ de su izquierda:

```text
!nvidia-smi --query-gpu=name,memory.total --format=csv
```

`nvidia-smi` es el programa de NVIDIA que informa el estado de la tarjeta. **Verifica** que aparece un nombre y su
memoria. Si dice `command not found`, el entorno no tiene GPU: repite el punto 2.

## Paso 5: Conectar Drive

Ejecuta la **celda 2** y acepta el permiso. Google advierte que el cuaderno podrá ver **todo tu Drive**, no solo la carpeta
`vision`. Por eso no se ejecutan cuadernos ajenos con Drive conectado. Si te incomoda, usa una cuenta de Google solo para
el bootcamp.

**Verifica**: la celda termina con `Mounted at /content/drive`.

La celda también borra algunas opciones que Colab define para sí mismo y que harían fallar tu entorno.

## Paso 6: Preparar el proyecto

Ejecuta la **celda 3**. Tarda varios minutos, porque descarga más de 3 GB. Hace, en orden:

| Líneas | Para qué |
|---|---|
| `unzip` | Copia tu proyecto a `/content/vision`, el disco rápido |
| `curl` y `sha256sum` | Descarga `yolo26n.pt` y comprueba su huella |
| `uv-install.sh` | Instala la misma versión de uv que tienes |
| `uv sync --project colab --locked` | Instala las versiones exactas de `colab/uv.lock` |
| `yolo settings` | Apaga el envío de datos de uso |

**Verifica** las dos señales: `models/yolo26n.pt: OK` y, en la última línea, `GPU: True`.

## Paso 7: Medir la diferencia

La **celda 4** entrena la variante `pretrained`, la misma de la práctica 02. Ejecútala y busca la línea `real` del final:
es el tiempo total. En tu equipo, mide lo mismo:

```bash
cd ~/code/vision
time uv run python try_train.py pretrained
```

Anota los dos tiempos y la GPU que te tocó. Como referencia, una CPU de escritorio de 8 núcleos tardó 1 min 43 s. Con
un dataset tan pequeño e imágenes de 320, la GPU pasa buena parte del tiempo esperando datos: la ventaja crece con 640.

Compara también la nota final. Será parecida, no idéntica: es lo que explica
[Un modelo reproducible](../1-teoria/05-un-modelo-reproducible.md).

## Paso 8: Soltar la GPU

**Por qué**: el tiempo de GPU sin usar también cuenta para tu cupo. En **Entorno de ejecución > Desconectar y eliminar
entorno de ejecución** (*Runtime > Disconnect and delete runtime*) devuelves la máquina.

Todo lo de `/content` desaparece, incluido `runs/try`. En el proyecto, los resultados van a Drive.

## Paso 9: Guardar tu trabajo

```bash
cd ~/code/vision
git add colab
git commit -m "feat: add Colab training environment"
git status --short
```

La última orden no imprime nada.

> **Sobre esta práctica**: las celdas 3 a 6 se probaron en un equipo con Linux y sin GPU, con las rutas cambiadas; no en Colab. Los menús y la GPU
> dependen de Colab y pueden variar.

## ✅ Resultado

- [ ] La celda 3 terminó con `GPU: True`
- [ ] Tengo el tiempo en CPU, el tiempo en GPU y el nombre de la GPU
- [ ] Desconecté el entorno al terminar

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `cannot find or open .../vision-v1.zip` | La carpeta de Drive tiene otro nombre | Debe ser `vision`, en minúsculas y en **Mi unidad** |
| `GPU: False` | El entorno no tiene GPU | Paso 4, punto 2, y ejecuta desde la celda 1 |
| `The lockfile ... needs to be updated` | Editaste `colab/pyproject.toml` | Copia la carpeta de nuevo |
| Colab no ofrece GPU | Agotaste el cupo | Espera unas horas, o sigue en tu equipo |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 03 — Cortar y reanudar](03-cortar-y-reanudar.md) | [Proyecto — Modelo v1](../3-proyecto/README.md) |
