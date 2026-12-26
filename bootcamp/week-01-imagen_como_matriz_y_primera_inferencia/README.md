# Semana 01 — La imagen como matriz y tu primera inferencia

> Una foto es una tabla de números, y un modelo es un programa que busca patrones en ella. Esta semana
> ves las dos cosas por dentro y mides tu punto de partida.

## 🎯 Objetivos de la Semana

Al terminar eres capaz de:

- Elegir entre clasificación, detección y segmentación
- Leer, recortar y transformar una imagen como array, sin confundir ejes ni canales
- Explicar los cambios que convierten una foto en un tensor
- Detectar objetos con un modelo preentrenado y leer clase, caja y confianza
- Elegir un umbral según el error que más cuesta
- Aplicar reglas básicas de licencia, privacidad y seguridad

## 📋 Prerrequisitos

| Necesitas | Detalle |
|---|---|
| Python | Variables, funciones, listas, diccionarios y ciclos |
| Equipo | 8 GB de RAM y 5 GB libres. No necesitas tarjeta gráfica |
| Sistema | Ubuntu 24.04, o Windows 10/11 con WSL2 (se instala en la práctica 01) |
| Dominio | El que te asigna tu instructor |

Terminal, uv y git se explican al usarlos.

## 📝 Contenidos

### Teoría

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Qué es la detección de objetos](1-teoria/01-que-es-la-deteccion-de-objetos.md) | 25 min |
| 02 | [La imagen como matriz](1-teoria/02-la-imagen-como-matriz.md) | 35 min |
| 03 | [De imagen a tensor](1-teoria/03-de-imagen-a-tensor.md) | 30 min |
| 04 | [Qué devuelve el modelo](1-teoria/04-que-devuelve-el-modelo.md) | 35 min |
| 05 | [Licencias, privacidad y seguridad](1-teoria/05-licencias-privacidad-y-seguridad.md) | 25 min |

### Prácticas

| # | Archivo | Tiempo |
|:--:|---|:--:|
| 01 | [Entorno con uv](2-practicas/01-entorno-con-uv.md) | 1 h 15 min |
| 02 | [La imagen por dentro](2-practicas/02-la-imagen-por-dentro.md) | 1 h 15 min |
| 03 | [Primera detección](2-practicas/03-primera-deteccion.md) | 1 h |
| 04 | [Umbral y casos difíciles](2-practicas/04-umbral-y-casos-dificiles.md) | 1 h |

### Proyecto

[Detector base de tu dominio](3-proyecto/README.md): ficha, programa por carpetas e informe de fallos.

## ⏱️ Distribución del Tiempo (10 horas)

| Actividad | Horas |
|---|:--:|
| Teoría | 2,5 |
| Prácticas | 4,5 |
| Proyecto | 2,5 |
| Autoevaluación con la rúbrica | 0,5 |
| **Total** | **10** |

## 🎩 Trucos y atajos

- **Detectar sin escribir un programa**: `uv run yolo predict model=models/yolo26n.pt
  source=photos/bus.jpg` guarda la foto anotada dentro de `runs/`.
- **Solo algunas clases**: `model.predict(..., classes=[0, 5])` entrega solo personas y buses.
- **Ver los tiempos**: `result.speed` separa preproceso, modelo y postproceso en milisegundos. La
  primera foto siempre tarda más: no la uses para medir.

## 📌 Entregables

- Los programas de las prácticas en `~/code/vision`
- `domain.toml`, `detect.py` y `report.md` completos
- La [rúbrica](rubrica-evaluacion.md) respondida antes de mirar las respuestas

## ✅ Verificación

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 01
# 11/11 comprobaciones superadas.
```

## 🔗 Navegación

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Bootcamp YOLO con Python — Índice de semanas](../README.md) | [Qué es la detección de objetos](1-teoria/01-que-es-la-deteccion-de-objetos.md) |
