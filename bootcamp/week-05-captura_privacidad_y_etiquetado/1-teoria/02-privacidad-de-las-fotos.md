# Privacidad de las fotos

> Ahora guardas decenas de fotos y las conservas meses. Lo que se coló en una se coló en el dataset.

**Tiempo estimado**: 20 min

## 🎯 Objetivos

- Revisar una foto en busca de datos personales
- Explicar qué son los metadatos y por qué se borran
- Decidir dónde se guardan las fotos y cuándo se eliminan

## 1. Lo que se ve

En la semana 01 fijaste la regla: objetos, no personas. Con 80 fotos es fácil que algo se escape. Busca en
cada una:

- Caras, también las lejanas y las de cuadros o fotos en la pared
- **Reflejos** en pantallas, vidrios, cucharas y electrodomésticos
- Placas, documentos, recetas, facturas y correos en una pantalla
- Direcciones y nombres en cajas o sobres

**Si aparece algo, borra la foto y tómala de nuevo.** Difuminar tiene dos problemas: a veces se puede reconocer
a la persona por el resto de la escena, y el modelo aprende la mancha.

## 2. Lo que no se ve

Los **metadatos EXIF** viajan dentro del archivo: ubicación, fecha y modelo del teléfono. Con la ubicación de
diez fotos se sabe dónde vives.

![Una foto cruda y su versión limpia](../0-assets/01-limpieza.svg)

EXIF también guarda la **orientación**. Muchos teléfonos guardan la foto acostada y una nota que dice "gírala".
Unos programas leen la nota y otros no. Si etiquetas la foto derecha y entrenas con la acostada, todas las cajas
quedan mal. Por eso la limpieza hace dos cosas, en este orden:

1. Gira los píxeles según la nota
2. Guarda solo los píxeles, sin metadatos

## 3. Si tu dominio necesita personas

Una imagen en la que se reconoce a alguien es un dato personal. En Colombia, la Ley 1581 de 2012 pide, como regla
general, autorización **previa, expresa e informada** del titular. Eso significa que la persona sabe para qué se
usa su foto antes de que la tomes, y que puede pedir que la elimines.

Para este bootcamp no hace falta: elige objetos. Si tu dominio lo exige, habla con tu instructor antes de tomar
la primera foto. Esto es una explicación para aprender, no asesoría legal.

## 4. Dónde viven y cuándo mueren

| Lugar | ¿Van las fotos? |
|---|---|
| `photos/` y `datasets/` en tu equipo | Sí. Git las ignora |
| Label Studio en tu equipo | Sí. Guarda **otra copia** en un volumen de Docker |
| GitHub | No. Solo va un resumen con cantidades y una huella |
| Google Colab, semana 06 | Sí: salen de tu equipo hacia un servidor de Google. Decide antes si puedes |

Si debes eliminar una foto, bórrala de `photos/raw`, de Label Studio y de cada dataset. Un modelo ya entrenado
con ella no la olvida: hay que entrenarlo de nuevo.

## 🧯 Errores comunes

| Error | Riesgo | Qué hacer |
|---|---|---|
| Enviar fotos por chat para pasarlas al equipo | Quedan copias que no controlas | Usa el cable USB |
| Borrar solo de `photos/clean` | La siguiente limpieza la vuelve a crear | Borra el original |
| Publicar "solo un par" de fotos en el repo | Git conserva el historial aunque las borres | Nunca las agregues |

## ✅ Comprueba que lo entendiste

- [ ] Nombro tres reflejos posibles en mi dominio
- [ ] Explico por qué se gira la foto antes de borrar sus metadatos
- [ ] Sé en cuántos lugares queda una copia de cada foto

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Qué hace bueno un dataset](01-que-hace-bueno-un-dataset.md) | [Docker en lo esencial](03-docker-en-lo-esencial.md) |
