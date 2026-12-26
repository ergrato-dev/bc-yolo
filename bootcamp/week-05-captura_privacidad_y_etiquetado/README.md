# Semana 05 — Captura, privacidad y etiquetado

> Hasta hoy usaste lo que otros enseñaron al modelo. Esta semana preparas lo que tú le vas a enseñar.

## 🎯 Objetivos de la Semana

Al terminar eres capaz de:

- Planear y tomar fotos variadas de tu dominio
- Quitar los datos personales visibles y los metadatos
- Levantar Label Studio y PostgreSQL con Docker, solo para tu equipo
- Escribir una guía de etiquetado y medir si es clara
- Leer y escribir etiquetas en formato YOLO
- Repartir las fotos en train, val y test sin fuga de datos

## 📋 Prerrequisitos

- La [Semana 04](../week-04-cnn_y_deteccion_por_dentro/README.md) terminada: `check_week.py 04` en 14/14
- `domain.toml` con tus clases definitivas
- 5 GB libres en disco
- **Fotos en días distintos**: si puedes, empieza la práctica 01 uno o dos días antes

## 📝 Contenidos

### Teoría

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Qué hace bueno un dataset](1-teoria/01-que-hace-bueno-un-dataset.md) | 25 min |
| 02 | [Privacidad de las fotos](1-teoria/02-privacidad-de-las-fotos.md) | 20 min |
| 03 | [Docker en lo esencial](1-teoria/03-docker-en-lo-esencial.md) | 30 min |
| 04 | [Etiquetar con una guía](1-teoria/04-etiquetar-con-una-guia.md) | 30 min |
| 05 | [Formato YOLO y particiones](1-teoria/05-formato-yolo-y-particiones.md) | 30 min |

### Prácticas

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Capturar y limpiar](2-practicas/01-capturar-y-limpiar.md) | 1 h 15 min |
| 02 | [Label Studio en Docker](2-practicas/02-label-studio-en-docker.md) | 45 min |
| 03 | [Etiquetar un piloto](2-practicas/03-etiquetar-un-piloto.md) | 1 h |
| 04 | [Leer y comparar etiquetas](2-practicas/04-leer-y-comparar-etiquetas.md) | 45 min |

### Proyecto

[Dataset v1](3-proyecto/README.md): 80 fotos etiquetadas, repartidas por sesión y con huella.

## ⏱️ Distribución del Tiempo (10 horas)

| Actividad | Horas |
|---|:--:|
| Teoría | 2,25 |
| Prácticas | 3,75 |
| Proyecto | 3 |
| Repaso de errores | 0,5 |
| Autoevaluación con la rúbrica | 0,5 |
| **Total** | **10** |

## 🎩 Trucos y atajos

- **Teclado y mouse**: una mano en los números de clase y la otra dibuja. Es mucho más rápido que buscar botones.
- **Tandas cortas**: 20 minutos y descanso. Las cajas flojas aparecen cuando te cansas.
- **Exporta al terminar cada tanda**: un ZIP pequeño es tu copia de seguridad.

## 📌 Entregables

- `clean_photos.py` y 80 fotos limpias, que se quedan en tu equipo
- `labeling/compose.yaml`, sin claves
- `labeling_guide.md` con la medida de consistencia
- `dataset.py` completo, `dataset_v1.json` y `dataset_report.md`
- La [rúbrica](rubrica-evaluacion.md) respondida antes de mirar las respuestas

## ✅ Verificación

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 05
# 16/16 comprobaciones superadas.
```

## 🔗 Navegación

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Glosario — Semana 04](../week-04-cnn_y_deteccion_por_dentro/5-glosario/README.md) | [Qué hace bueno un dataset](1-teoria/01-que-hace-bueno-un-dataset.md) |
