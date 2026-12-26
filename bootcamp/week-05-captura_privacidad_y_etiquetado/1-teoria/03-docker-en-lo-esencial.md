# Docker en lo esencial

> Para etiquetar necesitas una aplicación web y una base de datos. Docker las levanta con un comando y las quita
> sin dejar rastro.

**Tiempo estimado**: 30 min

## 🎯 Objetivos

- Distinguir imagen, contenedor y volumen
- Leer un archivo `compose.yaml`
- Explicar quién puede entrar a un puerto publicado

## 1. El problema

Label Studio pide su versión de Python, decenas de paquetes y una base de datos. Instalar todo eso junto a tus
proyectos crea conflictos. Un **contenedor** es un programa que corre aislado, con sus propios archivos y su propia
red. uv aísla paquetes de Python; Docker aísla el programa entero.

## 2. Cuatro palabras

| Palabra | Qué es | Se parece a |
|---|---|---|
| **Imagen** | Plantilla de solo lectura con el programa y lo que necesita | Una clase de Python |
| **Contenedor** | Una imagen en ejecución | Un objeto creado con esa clase |
| **Volumen** | Carpeta que administra Docker y que sobrevive al contenedor | Un disco externo |
| **Puerto** | Número por el que un programa recibe conexiones | La puerta de un edificio |

Lo que un contenedor escribe fuera de un volumen se pierde al borrarlo. Por eso las fotos y las etiquetas van en
volúmenes.

Una imagen se nombra `nombre:etiqueta`, como `postgres:18.7-alpine3.24`. La etiqueta fija la versión: sin ella,
Docker trae la más nueva de ese día y tu instalación deja de ser repetible.

## 3. Docker Compose

**Docker Compose** levanta varios contenedores descritos en un archivo, `compose.yaml`. YAML es un formato de
texto en el que los espacios de la izquierda indican qué va dentro de qué.

![El navegador, los dos contenedores y sus volúmenes](../0-assets/02-contenedores.svg)

Fragmento del archivo que usas en la práctica 02:

```yaml
services:
  labelstudio:
    image: heartexlabs/label-studio:1.23.2
    ports:
      - "127.0.0.1:8080:8080"
    volumes:
      - files:/label-studio/data
```

- `services` lista los contenedores. Dentro de Compose se llaman entre sí por ese nombre: Label Studio encuentra
  la base de datos en `db`.
- `ports` se lee `dirección:puerto de tu equipo:puerto del contenedor`.
- `volumes` se lee `volumen:carpeta dentro del contenedor`.

**PostgreSQL** es una base de datos: un programa que guarda información en tablas. Label Studio escribe ahí tus
cajas. No la consultas directamente hasta la semana 09.

## 4. Quién puede entrar

`127.0.0.1` es la dirección con la que un equipo se llama a sí mismo. Con `127.0.0.1:8080:8080` solo entras tú.
Si escribes `8080:8080`, Docker escucha en todas las redes y **cualquiera en el mismo Wi-Fi llega a la página**.

Las contraseñas van en un archivo `.env`, que Compose lee y git ignora. Así puedes publicar `compose.yaml` sin
publicar tus claves.

## 5. Comandos que usas

| Comando | Qué hace | ¿Borra tus etiquetas? |
|---|---|:--:|
| `docker compose up -d` | Crea y arranca los contenedores en segundo plano | No |
| `docker compose ps` | Muestra su estado | No |
| `docker compose logs` | Muestra sus mensajes | No |
| `docker compose stop` | Los detiene | No |
| `docker compose down` | Los detiene y los borra; los volúmenes quedan | No |
| `docker compose down -v` | Borra también los volúmenes | **Sí, todas** |

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `port is already allocated` | Otro programa usa el 8080 | Cambia el primer número: `127.0.0.1:8081:8080` |
| `permission denied` al usar `docker` | Tu usuario no está en el grupo `docker` | Práctica 02, paso 1 |
| Desaparecieron las etiquetas | Usaste `down -v` | No se recuperan. Exporta con frecuencia |

## ✅ Comprueba que lo entendiste

- [ ] Explico la diferencia entre imagen y contenedor
- [ ] Digo qué pasa con las etiquetas después de `docker compose down`
- [ ] Leo `127.0.0.1:8081:8080` y sé qué dirección escribo en el navegador (respuesta: `http://localhost:8081`)

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Privacidad de las fotos](02-privacidad-de-las-fotos.md) | [Etiquetar con una guía](04-etiquetar-con-una-guia.md) |
