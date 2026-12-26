# Semana 06 — Transfer learning y primer entrenamiento

> Tu dataset ya existe. Esta semana un modelo aprende de él, y tú aprendes a saber si de verdad aprendió.

## 🎯 Objetivos de la Semana

Al terminar eres capaz de:

- Explicar por qué se parte de un modelo ya entrenado
- Entrenar un detector con tus clases y tus fotos
- Leer las curvas y reconocer cuándo faltan épocas, faltan datos o la tasa es alta
- Usar una GPU de Colab sin perder el trabajo en un corte
- Dejar un registro que permite repetir el modelo

## 📋 Prerrequisitos

- La [Semana 05](../week-05-captura_privacidad_y_etiquetado/README.md) terminada: `check_week.py 05` en 16/16
- `models/yolo26n.pt` y `report.md` de la semana 01
- 3 GB libres en disco
- Una cuenta de Google. Si no puedes subir tus fotos, hay una alternativa en tu equipo

## 📝 Contenidos

### Teoría

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Partir de lo aprendido](1-teoria/01-partir-de-lo-aprendido.md) | 25 min |
| 02 | [El entrenamiento de un detector](1-teoria/02-el-entrenamiento-de-un-detector.md) | 30 min |
| 03 | [Leer las curvas de un detector](1-teoria/03-leer-las-curvas-de-un-detector.md) | 25 min |
| 04 | [Colab y los cortes](1-teoria/04-colab-y-los-cortes.md) | 25 min |
| 05 | [Un modelo reproducible](1-teoria/05-un-modelo-reproducible.md) | 15 min |
| — | [Anexo — Runpod, opcional y de pago](1-teoria/06-anexo-runpod.md) | Aparte |

### Prácticas

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Ensayar antes de entrenar](2-practicas/01-ensayar-antes-de-entrenar.md) | 40 min |
| 02 | [Comparar puntos de partida](2-practicas/02-comparar-puntos-de-partida.md) | 1 h 15 min |
| 03 | [Cortar y reanudar](2-practicas/03-cortar-y-reanudar.md) | 35 min |
| 04 | [Preparar Colab](2-practicas/04-preparar-colab.md) | 1 h |

### Proyecto

[Modelo v1](3-proyecto/README.md): tu primer detector, con su registro y su comparación antes y después.

## ⏱️ Distribución del Tiempo (10 horas)

| Actividad | Horas |
|---|:--:|
| Teoría | 2 |
| Prácticas | 3,5 |
| Proyecto | 3,25 |
| Repaso de errores | 0,75 |
| Autoevaluación con la rúbrica | 0,5 |
| **Total** | **10** |

## 🎩 Trucos y atajos

- **Aprovecha la espera**: mientras entrena, lee la teoría siguiente o responde la rúbrica. No mires la barra.
- **Un nombre por intento**: `--name v1-prueba` evita pisar un resultado bueno.
- **Colab por la mañana**: si no te asignan GPU, prueba a otra hora antes de pagar.

## 📌 Entregables

- `try_train.py` y `curves.py`
- `train.py` completo y `colab/`
- `model_v1.json` y `training_report.md`. Los pesos se quedan en tu equipo
- La [rúbrica](rubrica-evaluacion.md) respondida antes de mirar las respuestas

## ✅ Verificación

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 06
# 15/15 comprobaciones superadas.
```

## 🔗 Navegación

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Glosario — Semana 05](../week-05-captura_privacidad_y_etiquetado/5-glosario/README.md) | [Partir de lo aprendido](1-teoria/01-partir-de-lo-aprendido.md) |
