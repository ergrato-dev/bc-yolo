# Semana 03 — Redes neuronales con PyTorch

> Hasta ahora usaste un modelo entrenado por otros. Esta semana entrenas el tuyo y ves cada número que
> cambia por dentro.

## 🎯 Objetivos de la Semana

Al terminar eres capaz de:

- Calcular a mano la salida, la pérdida y un paso de ajuste de una neurona
- Escribir un ciclo de entrenamiento en PyTorch
- Separar entrenamiento y validación sin fuga de datos
- Reconocer sobreajuste, etiquetas mal puestas y una tasa inadecuada
- Guardar y cargar un modelo de forma segura
- Comparar un modelo con una línea base

## 📋 Prerrequisitos

- La [Semana 02](../week-02-opencv_geometria_y_video/README.md) terminada: `check_week.py 02` en 11/11
- Los objetos de tu dominio a mano para fotografiarlos, en dos lugares distintos

## 📝 Contenidos

### Teoría

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [La neurona y la red](1-teoria/01-la-neurona-y-la-red.md) | 35 min |
| 02 | [La función de pérdida](1-teoria/02-la-funcion-de-perdida.md) | 30 min |
| 03 | [El gradiente](1-teoria/03-el-gradiente.md) | 35 min |
| 04 | [El ciclo de entrenamiento](1-teoria/04-el-ciclo-de-entrenamiento.md) | 40 min |

### Prácticas

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Una neurona a mano](2-practicas/01-una-neurona-a-mano.md) | 1 h |
| 02 | [Autograd y tasa de aprendizaje](2-practicas/02-autograd-y-tasa.md) | 45 min |
| 03 | [Ciclo de entrenamiento](2-practicas/03-ciclo-de-entrenamiento.md) | 1 h 15 min |
| 04 | [Leer las curvas](2-practicas/04-leer-las-curvas.md) | 1 h |

### Proyecto

[Clasificador de recortes](3-proyecto/README.md) con las clases de tu dominio.

## ⏱️ Distribución del Tiempo (10 horas)

| Actividad | Horas |
|---|:--:|
| Teoría | 2,3 |
| Prácticas | 4 |
| Proyecto | 2,5 |
| Toma de fotos adicionales y repaso de errores | 0,7 |
| Autoevaluación con la rúbrica | 0,5 |
| **Total** | **10** |

## 🎩 Trucos y atajos

- **Prueba con pocos datos primero**: una red que no logra memorizar 10 fotos tiene un error en el código.
  Es la comprobación más barata que existe.
- **Ver las formas de cada capa**: `for layer in model: x = layer(x); print(x.shape)`.
- **Ver la mejor época**: `python3 -c "import json; print(json.load(open('output/classifier.json'))['best'])"`.

## 📌 Entregables

- `neuron.py` y `test_neuron.py`, con las pruebas en verde
- `shapes.py` y un modelo de figuras con al menos 90 % de exactitud
- `classifier.py` y `classifier_report.md` completos
- La [rúbrica](rubrica-evaluacion.md) respondida antes de mirar las respuestas

## ✅ Verificación

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 03
# 11/11 comprobaciones superadas.
```

## 🔗 Navegación

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Glosario — Semana 02](../week-02-opencv_geometria_y_video/5-glosario/README.md) | [La neurona y la red](1-teoria/01-la-neurona-y-la-red.md) |
