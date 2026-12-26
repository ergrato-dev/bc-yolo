# Colab y los cortes

> Google te presta una GPU sin costo, y te la puede quitar en cualquier momento. Se trabaja contando con eso.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Explicar por qué una GPU acelera el entrenamiento
- Saber qué se pierde y qué se conserva cuando Colab se desconecta
- Reanudar un entrenamiento desde un punto de control

## 1. Por qué una GPU

Una red repite millones de multiplicaciones que no dependen unas de otras. La **CPU** tiene pocos núcleos muy versátiles;
la **GPU** (*tarjeta gráfica*) tiene miles de núcleos simples que trabajan a la vez. **CUDA** es el sistema con el que
PyTorch usa las GPU de NVIDIA.

Tu equipo tiene instalada la variante de PyTorch para CPU, que pesa mucho menos. En Colab instalas la **misma versión** con
CUDA.

## 2. Qué es Colab

**Google Colab** ejecuta código Python en un computador de Google, al que llegas desde el navegador. Ese computador es
una **máquina virtual**: un equipo simulado, que se crea para ti y se borra después.

El código se escribe en un **cuaderno** (*notebook*), un archivo `.ipynb` con **celdas** que se ejecutan una por una:

| La celda empieza con | Qué ejecuta |
|---|---|
| Nada | Python |
| `!` | Esa línea, en la terminal |
| `%%bash` | Toda la celda, en la terminal |

## 3. Los límites de la versión gratuita

Google [lo explica en sus preguntas frecuentes](https://research.google.com/colaboratory/faq.html):

- La GPU **no está garantizada**: a veces no hay, y el modelo asignado varía.
- La sesión dura **como máximo 12 horas**, y a menudo menos.
- Se corta por inactividad. Google no publica cuántos minutos espera.
- Si dejas una GPU sin usar, gastas tu cupo. Al terminar, desconéctate.

## 4. Qué sobrevive a un corte

![Lo que se borra y lo que queda en Drive](../0-assets/04-corte.svg)

El disco de la máquina virtual está en `/content` y **se borra completo**. **Google Drive**, tu carpeta en la nube, se
puede conectar a la máquina y conserva lo que escribas allí. Por eso los datos y el entorno van a `/content`, que es
rápido y se puede reconstruir, y los resultados van a Drive.

## 5. El punto de control

Al terminar cada época, Ultralytics escribe `last.pt`. Es un **punto de control** (*checkpoint*): los pesos y además el
número de época, el estado del optimizador y la mejor nota. Con eso, `resume=True` sigue donde iba. Pierdes, como mucho,
la época que estaba a medias.

Al terminar del todo, Ultralytics **borra** de `last.pt` lo que ya no necesita y anota la época `-1`. Ese archivo ya
no se puede reanudar.

> ⚠️ Si pides `resume=True` sobre un entrenamiento terminado, la versión 8.4.248 no da error: **empieza otro desde cero
> con un dataset de ejemplo** y lo guarda en otra carpeta. Por eso `train.py` mira primero la época de `last.pt`.

## 6. Privacidad

Tus fotos salen de tu equipo hacia dos servicios de Google: Drive y Colab. Antes de subirlas:

- Revisa que sean las de `photos/clean`, sin personas ni metadatos.
- Si el dueño del lugar no autorizó subirlas a la nube, **no las subas**. Entrena en tu equipo con `imgsz=320`: es más
  lento, pero posible.
- No compartas la carpeta de Drive. Bórrala cuando termines el bootcamp y vacía la papelera.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Entrené tres horas y no hay nada | Los resultados estaban en `/content` | `--project` en una ruta de Drive |
| "No se puede conectar a la GPU" | Agotaste el cupo, o hay mucha demanda | Espera unas horas o entrena en tu equipo |
| Todo va lento aunque hay GPU | PyTorch no la detecta | `torch.cuda.is_available()` debe dar `True` |

## ✅ Comprueba que lo entendiste

- [ ] Digo qué pierdo si Colab se corta en la época 47 (respuesta: lo avanzado de la época 47; sigo desde la última
  terminada)
- [ ] Explico por qué los datos van a `/content` y los resultados a Drive
- [ ] Sé si tengo permiso para subir mis fotos

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Leer las curvas de un detector](03-leer-las-curvas-de-un-detector.md) | [Un modelo reproducible](05-un-modelo-reproducible.md) |
