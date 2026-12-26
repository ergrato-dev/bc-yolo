# Semana 02 — OpenCV, geometría y video

> Una detección solo sirve si la caja cae donde debe y llega a tiempo. Esta semana controlas las
> coordenadas y el reloj.

## 🎯 Objetivos de la Semana

Al terminar eres capaz de:

- Adaptar cualquier foto al tamaño del modelo sin deformarla
- Convertir cajas entre formatos y devolverlas a la foto original
- Leer y escribir video sin perder fotogramas
- Medir si tu equipo procesa en tiempo real
- Decidir cada cuántos fotogramas detectar, con una razón
- Escribir pruebas automáticas con `assert`

## 📋 Prerrequisitos

- La [Semana 01](../week-01-imagen_como_matriz_y_primera_inferencia/README.md) terminada: `check_week.py 01` en 11/11
- Un celular o una cámara para grabar un video corto
- [VLC](https://www.videolan.org/vlc/) para ver los resultados

## 📝 Contenidos

### Teoría

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Redimensionar sin deformar](1-teoria/01-redimensionar-sin-deformar.md) | 35 min |
| 02 | [Formatos de caja](1-teoria/02-formatos-de-caja.md) | 35 min |
| 03 | [Qué es un video](1-teoria/03-que-es-un-video.md) | 35 min |
| 04 | [Tiempo real y presupuesto por fotograma](1-teoria/04-tiempo-real-y-presupuesto.md) | 35 min |

### Prácticas

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Letterbox](2-practicas/01-letterbox.md) | 1 h 15 min |
| 02 | [Formatos de caja](2-practicas/02-formatos-de-caja.md) | 45 min |
| 03 | [Leer y crear video](2-practicas/03-leer-y-crear-video.md) | 1 h |
| 04 | [Detectar en video](2-practicas/04-detectar-en-video.md) | 1 h |

### Proyecto

[Visor de detecciones](3-proyecto/README.md) para foto, video y cámara.

## ⏱️ Distribución del Tiempo (10 horas)

| Actividad | Horas |
|---|:--:|
| Teoría | 2,3 |
| Prácticas | 4 |
| Proyecto | 2,5 |
| Repaso de errores y video propio | 0,7 |
| Autoevaluación con la rúbrica | 0,5 |
| **Total** | **10** |

## 🎩 Trucos y atajos

- **Saltar sin decodificar**: `capture.grab()` avanza un fotograma sin convertirlo en imagen. Es más
  rápido que `read()` cuando vas a descartarlo.
- **Ir a un punto del video**: `capture.set(cv2.CAP_PROP_POS_FRAMES, 60)` salta al fotograma 60. Es
  aproximado en algunos videos: compruébalo antes de confiar.
- **Mirar una línea del JSONL**: `head -n 1 output/domain.jsonl | python3 -m json.tool` la muestra
  ordenada.

## 📌 Entregables

- `geometry.py` y `test_geometry.py`, con las pruebas en verde
- `viewer.py` y `video_report.md` completos
- La [rúbrica](rubrica-evaluacion.md) respondida antes de mirar las respuestas

## ✅ Verificación

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 02
# 11/11 comprobaciones superadas.
```

## 🔗 Navegación

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Glosario — Semana 01](../week-01-imagen_como_matriz_y_primera_inferencia/5-glosario/README.md) | [Redimensionar sin deformar](1-teoria/01-redimensionar-sin-deformar.md) |
