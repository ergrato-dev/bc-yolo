# Práctica 01 — Entorno con uv

> Al terminar tienes un proyecto que se instala igual en tu equipo, en el de tu instructor y en un
> servidor. Todas las semanas trabajan sobre él.

**Tiempo estimado**: 1 h 15 min (depende de tu conexión: el entorno ocupa 1,3 GB)

## 🎯 Qué vas a conseguir

- Ubuntu 24.04 con las librerías que necesita OpenCV
- uv instalado en una versión fija
- El proyecto `~/code/vision` con todas sus dependencias
- Dos fotos de prueba y tu primer commit

## 📋 Antes de empezar

Necesitas 5 GB libres en disco y 8 GB de RAM. Los comandos se escriben en una **terminal de Ubuntu**.
El símbolo `#` al inicio de una línea marca un comentario o la salida esperada: no se escribe.

## Paso 1: Tener Ubuntu 24.04

**Si ya usas Ubuntu 24.04**, pasa al paso 2.

**Si usas Windows 10 u 11**, instala WSL2, que ejecuta Ubuntu dentro de Windows. Abre **PowerShell
como administrador** (menú Inicio, escribe `PowerShell`, clic derecho, **Ejecutar como
administrador**) y ejecuta:

```powershell
wsl --install -d Ubuntu-24.04
```

Reinicia si Windows lo pide. Luego abre **Ubuntu 24.04** desde el menú Inicio. La primera vez te pide
crear un usuario y una contraseña. La contraseña no se ve mientras la escribes: es normal.

**Verifica**, ya en la terminal de Ubuntu:

```bash
grep PRETTY_NAME /etc/os-release
# PRETTY_NAME="Ubuntu 24.04.3 LTS"
```

El último número puede ser distinto. Lo importante es `24.04`.

## Paso 2: Instalar las librerías del sistema

**Por qué**: OpenCV está escrito en C++ y usa librerías gráficas de Linux. Un Ubuntu mínimo no las
trae, y sin ellas `import cv2` falla con `libxcb.so.1: cannot open shared object file`.

```bash
sudo apt-get update
sudo apt-get install -y git curl libgl1 libglib2.0-0t64
```

`sudo` te pide la contraseña que creaste en el paso 1.

**Verifica**:

```bash
dpkg -s libgl1 | grep Status
# Status: install ok installed
```

## Paso 3: Instalar uv

**Por qué**: uv instala Python y los paquetes de cada proyecto en una carpeta propia, sin mezclar
proyectos. Primero descargas el instalador a un archivo para poder leerlo antes de ejecutarlo.

```bash
cd ~
curl -LsSf https://astral.sh/uv/0.13.17/install.sh -o uv-install.sh
less uv-install.sh
```

`less` muestra el archivo. Avanza con la barra espaciadora y sal con la tecla `q`. Después ejecútalo y
bórralo:

```bash
cd ~
sh uv-install.sh
rm uv-install.sh
source "$HOME/.local/bin/env"
```

`source` hace que esta terminal encuentre el comando `uv`. Las terminales nuevas ya lo encuentran.

**Verifica**:

```bash
uv --version
# uv 0.13.17 (x86_64-unknown-linux-gnu)
```

## Paso 4: Crear el proyecto

**Por qué**: tu proyecto vive en `~/code/vision`, separado de la copia del bootcamp. Así puedes
actualizar el bootcamp sin tocar tu trabajo.

```bash
mkdir -p ~/code
cd ~/code
git clone https://github.com/ergrato-dev/bc-yolo.git
mkdir -p vision/photos/domain vision/output vision/models
STARTER=~/code/bc-yolo/bootcamp/week-01-imagen_como_matriz_y_primera_inferencia/3-proyecto/starter
cp "$STARTER/pyproject.toml" "$STARTER/uv.lock" vision/
cp "$STARTER/gitignore.txt" vision/.gitignore
```

Copiaste tres archivos:

| Archivo | Qué es | Impacto |
|---|---|---|
| `pyproject.toml` | La lista de paquetes que pide el proyecto, con versión exacta | Es lo que tú editas |
| `uv.lock` | Todos los paquetes, incluso los indirectos, con su huella | Garantiza la misma instalación en cualquier equipo. No se edita a mano |
| `.gitignore` | Lo que git debe ignorar | Evita publicar fotos y archivos pesados |

Abre `pyproject.toml` y lee sus comentarios:

```bash
cd ~/code/vision
cat pyproject.toml
```

La parte de `pytorch-cpu` pide la versión de PyTorch sin soporte para tarjeta gráfica. Ahorra varios
GB y basta hasta la semana 05.

**Verifica**:

```bash
cd ~/code/vision
ls -A
# .gitignore  models  output  photos  pyproject.toml  uv.lock
```

## Paso 5: Instalar las dependencias

```bash
cd ~/code/vision
uv sync --locked
```

uv descarga Python 3.13 si te falta, crea la carpeta `.venv` e instala todo ahí. Con `--locked` se
detiene si `uv.lock` no coincide con `pyproject.toml`, en lugar de cambiar versiones en silencio.

**Verifica**:

```bash
cd ~/code/vision
uv run python -c "import cv2, torch, ultralytics; print(cv2.__version__, torch.__version__, ultralytics.__version__)"
# 5.1.0 2.16.0+cpu 8.4.248
```

`uv run` ejecuta un comando dentro del entorno del proyecto. No necesitas activar nada.

## Paso 6: Desactivar el envío de estadísticas

**Por qué**: Ultralytics trae activada la opción `sync`, que envía estadísticas de uso a la empresa.
El bootcamp no la necesita.

```bash
cd ~/code/vision
uv run yolo settings sync=False
```

**Verifica**:

```bash
cd ~/code/vision
uv run python -c "from ultralytics.utils import SETTINGS; print(SETTINGS['sync'])"
# False
```

## Paso 7: Copiar las fotos de prueba

**Por qué**: Ultralytics incluye dos fotos de ejemplo. Al usar las mismas, tus números se pueden
comparar con los de esta guía.

```bash
cd ~/code/vision
ASSETS="$(uv run python -c 'from ultralytics.utils import ASSETS; print(ASSETS)')"
cp "$ASSETS/bus.jpg" "$ASSETS/zidane.jpg" photos/
```

**Verifica**:

```bash
cd ~/code/vision
ls photos
# bus.jpg  domain  zidane.jpg
```

## Paso 8: Primer commit

**Por qué**: git guarda la historia de tu trabajo. Un **commit** es una foto del proyecto en un
momento, a la que puedes volver. Si nunca usaste git, dile primero quién eres. Reemplaza el nombre y
el correo por los tuyos:

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu-correo@example.com"
```

Ahora crea el repositorio y el commit:

```bash
cd ~/code/vision
git init -b main
git add .gitignore pyproject.toml uv.lock
git commit -m "chore: create vision project"
```

**Verifica**:

```bash
cd ~/code/vision
git status --short
```

No debe imprimir nada: las fotos, los modelos y `.venv` están ignorados.

## ✅ Resultado

- [ ] `uv --version` muestra `0.13.17`
- [ ] Las tres librerías se importan con las versiones indicadas
- [ ] `sync` está en `False`
- [ ] Hay un commit y `git status --short` sale vacío

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `uv: command not found` | La terminal no conoce la ruta de uv | `source "$HOME/.local/bin/env"` o abre otra terminal |
| `libxcb.so.1` o `libGL.so.1: cannot open shared object file` | Faltan librerías del sistema | Repite el paso 2 |
| `The lockfile at uv.lock needs to be updated` | Editaste `pyproject.toml` | Copia de nuevo los dos archivos del paso 4 |
| `No space left on device` | Faltan 5 GB libres | Libera espacio y repite el paso 5 |
| `fatal: destination path 'bc-yolo' already exists` | Ya lo habías clonado | `cd ~/code/bc-yolo && git pull` y sigue con `mkdir` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Licencias, privacidad y seguridad](../1-teoria/05-licencias-privacidad-y-seguridad.md) | [Práctica 02 — La imagen por dentro](02-la-imagen-por-dentro.md) |
