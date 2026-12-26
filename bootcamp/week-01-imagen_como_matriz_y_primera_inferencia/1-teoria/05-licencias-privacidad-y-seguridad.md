# Licencias, privacidad y seguridad

> Un sistema de visión graba personas, usa software con condiciones y carga archivos que pueden
> ejecutar código. Estas tres cosas se deciden antes de escribir la primera línea.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Explicar qué te pide la licencia AGPL-3.0
- Decidir qué fotos puedes usar y cuáles no
- Comprobar un archivo de modelo antes de cargarlo

## 1. La licencia de Ultralytics

Una **licencia** dice qué puedes hacer con el software de otra persona. Ultralytics publica su código
y sus modelos con **AGPL-3.0**. En palabras simples:

| Puedes | A cambio |
|---|---|
| Usarlo, estudiarlo y modificarlo gratis | Conservas el aviso de licencia |
| Distribuir un programa que lo incluye | Publicas el código fuente con la misma licencia |
| Ofrecerlo como servicio en internet | Los usuarios del servicio también deben poder obtener el código fuente |

El último punto distingue a la AGPL de otras licencias libres. Ultralytics vende una **licencia
Enterprise** para quien no quiere publicar su código.

**Qué haces en este bootcamp**: tu proyecto declara `license = "AGPL-3.0-only"` en `pyproject.toml` y
en su ficha de dominio. Si más adelante quieres un producto cerrado, tienes dos caminos: comprar la
licencia Enterprise o usar otro modelo con licencia permisiva. En la semana 11 comparas alternativas.

Esto es una explicación para aprender, no asesoría legal.

## 2. Privacidad

La cara de una persona y la placa de un carro permiten identificar a alguien: son **datos
personales**. En Colombia los protege la Ley 1581 de 2012, que exige, entre otras cosas, autorización
del titular. Otros países tienen normas parecidas.

Reglas del bootcamp:

1. **Fotografía objetos, no personas.** Si aparece alguien, repite la foto.
2. **Nada de placas, documentos ni pantallas** con datos.
3. **Las fotos no se suben a git.** El `.gitignore` que copias en la práctica 01 excluye `photos/` y
   `output/`. La carpeta `output/` también cuenta: contiene las mismas fotos con cajas encima.
4. **Fotos de internet**: solo con una licencia que lo permita, y anotando la fuente.

Una foto también guarda datos que no ves, los **metadatos EXIF**: fecha, modelo del teléfono y, a
veces, la ubicación exacta. Desactiva la ubicación de la cámara antes de tomar tus fotos.

## 3. Un modelo es un archivo que puede ejecutar código

Un archivo `.pt` de PyTorch usa por dentro **pickle**, un formato de Python que puede ejecutar
instrucciones al abrirse. Cargar un `.pt` desconocido es como ejecutar un programa desconocido.

Las defensas son sencillas:

- Descarga modelos solo de su fuente oficial.
- Compara la **suma SHA-256**: una huella de 64 caracteres calculada a partir del contenido. Si cambia
  un solo byte, cambia la huella.

En la práctica 03 lo haces con `yolo26n.pt`. La suma confirma que tienes el mismo archivo que se
probó al escribir este bootcamp. No demuestra por sí sola que el autor original sea confiable.

## 4. Versiones fijas

En diciembre de 2024 alguien logró publicar versiones de Ultralytics con un programa oculto que minaba
criptomonedas. Quien instaló "la más nueva" en esas horas quedó infectado. Las versiones se retiraron
poco después.

Por eso este bootcamp:

- Fija la versión exacta de cada paquete y guarda las huellas en `uv.lock`.
- Usa solo versiones con 7 días o más de publicadas.
- Consulta los avisos de seguridad antes de fijarlas. El estado está en
  [`docs/stack-versions.md`](../../../docs/stack-versions.md).

## 🧯 Errores comunes

| Error | Riesgo | Qué hacer |
|---|---|---|
| "Es gratis, lo uso en mi producto cerrado" | Incumples la licencia | Publica el código o compra la licencia |
| Subir el dataset completo a GitHub | Expones a personas y sitios | Mantén `photos/` en `.gitignore` |
| Cargar un `.pt` recibido por chat | Puede ejecutar código en tu equipo | Usa la fuente oficial y verifica la suma |

## ✅ Comprueba que lo entendiste

- [ ] Sé qué debo publicar si ofrezco mi sistema por internet
- [ ] Sé por qué `output/` tampoco va a git
- [ ] Sé qué comprueba una suma SHA-256 y qué no

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Qué devuelve el modelo](04-que-devuelve-el-modelo.md) | [Práctica 01 — Entorno con uv](../2-practicas/01-entorno-con-uv.md) |
