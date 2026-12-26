# Práctica 02 — Label Studio en Docker

> Una aplicación web y su base de datos, en tu equipo y solo para ti.

**Tiempo estimado**: 45 min (depende de tu conexión: las imágenes ocupan cerca de 500 MB de descarga)

## 🎯 Qué vas a conseguir

- Docker instalado
- Label Studio funcionando en `http://localhost:8080`
- Tus claves fuera de git

## 📋 Antes de empezar

Lee [Docker en lo esencial](../1-teoria/03-docker-en-lo-esencial.md). Los comandos van en la terminal de Ubuntu.

## Paso 1: Instalar Docker

**Por qué**: es el programa que crea los contenedores. Comprueba si ya lo tienes:

```bash
cd ~
docker compose version
```

Si responde con un número de versión, pasa al paso 2. Si no, instálalo desde Ubuntu:

```bash
cd ~
sudo apt-get update
sudo apt-get install -y docker.io docker-compose-v2
```

Por defecto, solo el administrador puede usar Docker. Agrega tu usuario al grupo `docker`:

```bash
cd ~
sudo usermod -aG docker "$USER"
```

**Impacto**: quien está en ese grupo puede controlar todo el equipo por medio de Docker. Hazlo en tu computador
personal, no en uno compartido.

El cambio vale para sesiones nuevas. En Windows, cierra Ubuntu, abre **PowerShell**, ejecuta lo siguiente y vuelve a
abrir Ubuntu:

```powershell
wsl --shutdown
```

En Ubuntu sin Windows, cierra la sesión de tu usuario y entra de nuevo.

**Verifica**:

```bash
cd ~
docker compose version
docker ps
```

El primer comando muestra la versión. El segundo, una tabla vacía que empieza por `CONTAINER ID`.

## Paso 2: Copiar compose.yaml

**Por qué**: el archivo describe los dos contenedores con su versión exacta.

```bash
cd ~/code/vision
mkdir -p labeling
cp ~/code/bc-yolo/bootcamp/week-05-captura_privacidad_y_etiquetado/3-proyecto/starter/compose.yaml labeling/
cat labeling/compose.yaml
```

Búscalos en el archivo:

- `127.0.0.1:8080:8080`: solo entra tu equipo.
- `${POSTGRES_PASSWORD:?falta en .env}`: el valor sale de `.env`. Si no está, Compose se detiene con ese mensaje.
- `healthcheck`: pregunta cada 5 segundos si la base de datos responde. Label Studio espera a que diga que sí.

## Paso 3: Crear las claves

**Por qué**: van en un archivo aparte que git ignora. `openssl rand -hex 24` genera una clave al azar.

Primero ignora el archivo y después créalo:

```bash
cd ~/code/vision
echo 'labeling/.env' >> .gitignore
test -e labeling/.env || {
  echo "POSTGRES_PASSWORD=$(openssl rand -hex 24)"
  echo "LABEL_STUDIO_USERNAME=aprendiz@example.com"
  echo "LABEL_STUDIO_PASSWORD=$(openssl rand -hex 12)"
} > labeling/.env
chmod 600 labeling/.env
git check-ignore labeling/.env
# labeling/.env
```

`chmod 600` deja que solo tu usuario lea el archivo. `git check-ignore` repite el nombre si git lo ignora. El correo es
un nombre de usuario local: no hace falta que exista y nadie recibe mensajes.

## Paso 4: Levantar los contenedores

```bash
cd ~/code/vision/labeling
docker compose up -d
docker compose ps --format 'table {{.Service}}\t{{.State}}\t{{.Ports}}'
# SERVICE       STATE     PORTS
# db            running   5432/tcp
# labelstudio   running   127.0.0.1:8080->8080/tcp
```

La primera vez descarga las imágenes. **Verifica** que `PORTS` empiece por `127.0.0.1` y no por `0.0.0.0`.

Label Studio tarda cerca de un minuto en crear sus tablas la primera vez. Pregúntale si ya está listo:

```bash
cd ~/code/vision/labeling
curl -s -o /dev/null -w '%{http_code}\n' http://localhost:8080/health
# 200
```

Si responde `000`, espera unos segundos y repite.

## Paso 5: Entrar

Muestra tus claves:

```bash
cd ~/code/vision/labeling
grep LABEL_STUDIO .env
```

Abre `http://localhost:8080` en el navegador, escribe ese usuario y esa contraseña y pulsa **Log in**. Ves la página de
inicio, con el botón **Create Project**.

## Paso 6: Comprobar que los datos sobreviven

**Por qué**: vas a guardar horas de trabajo ahí. Antes de confiar, borra los contenedores y créalos de nuevo:

```bash
cd ~/code/vision/labeling
docker compose down
docker compose up -d
```

Espera a que `/health` responda `200` y actualiza el navegador. Entras con el mismo usuario: estaba en el volumen.

Cuando termines de trabajar, detenlos con `docker compose stop`. Para volver, `docker compose up -d`.

## Paso 7: Guardar tu trabajo

```bash
cd ~/code/vision
git add .gitignore labeling/compose.yaml
git commit -m "feat: run Label Studio with Docker Compose"
git status --short
```

La última orden no imprime nada. Si aparece `labeling/.env`, revisa el paso 3 antes de seguir.

## ✅ Resultado

- [ ] Entro a `http://localhost:8080`
- [ ] `PORTS` muestra `127.0.0.1`
- [ ] Sé qué comando borra mis etiquetas para siempre

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `permission denied while trying to connect` | La sesión es anterior al cambio de grupo | Repite el cierre de sesión del paso 1 |
| `Cannot connect to the Docker daemon` | El servicio está detenido | `sudo systemctl start docker` |
| `port is already allocated` | Otro programa usa el 8080 | En `compose.yaml`, `127.0.0.1:8081:8080`, y entra por `http://localhost:8081` |
| `password authentication failed` en `docker compose logs` | Creaste otro `.env` cuando la base ya existía | Recupera el anterior. Si aún no hay etiquetas: `docker compose down -v` y vuelve al paso 4 |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 01 — Capturar y limpiar](01-capturar-y-limpiar.md) | [Práctica 03 — Etiquetar un piloto](03-etiquetar-un-piloto.md) |
