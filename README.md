<p align="center">
  <img src="assets/bootcamp-header.svg" alt="Bootcamp YOLO con Python, Zero to Advanced" width="800">
</p>

<p align="center">
  <a href="README_EN.md">English version</a>
</p>

## 📋 Descripción

Bootcamp de **16 semanas a 10 h/semana (160 horas)** que lleva la visión por computador con YOLO **de
cero a avanzado**: desde entender que una foto es una tabla de números hasta operar un sistema que
detecta, cuenta en video y se vigila en producción.

Solo necesitas saber **Python**. Terminal, git, Docker, SQL y redes neuronales se explican paso a paso
en la semana que los necesita.

### 🎯 Al finalizar eres capaz de

- ✅ Explicar qué ocurre entre una foto y sus detecciones
- ✅ Crear un dataset propio, bien etiquetado y sin fuga entre particiones
- ✅ Entrenar, medir y mejorar un detector con evidencia
- ✅ Leer y modificar la arquitectura de YOLO
- ✅ Elegir entre detección, segmentación, pose y tracking
- ✅ Exportar a ONNX y optimizar para producción
- ✅ Publicar un servicio con FastAPI, PostgreSQL y Docker
- ✅ Vigilar un modelo en uso y volver atrás si empeora

<!-- uso-ia:inicio -->
## 🤖 Uso de IA e integridad académica

> [!IMPORTANT]
> **Puedes usar IA, pero es obligatorio declararla y citarla.** Toda entrega incluye un archivo
> `USO-IA.md`, también si no usaste IA. Sin esa declaración, la entrega no se evalúa. Ocultar el uso de
> IA se trata como plagio.

- 📜 [Política de uso de IA](docs/uso-de-ia.md): qué se declara, cómo se cita y cómo afecta la evaluación.
- 📝 [Plantilla `USO-IA.md`](docs/plantillas/USO-IA.md): cópiala en cada entrega.

Este material se elaboró con asistencia de IA generativa. El historial de commits registra la participación de Claude (Anthropic). El autor del bootcamp responde por su contenido.
<!-- uso-ia:fin -->

## 🗓️ Estructura del Bootcamp

| Fase | Semanas | Horas |
|---|:--:|:--:|
| 1. Fundamentos | 01-04 | 40 |
| 2. Datos y entrenamiento | 05-08 | 40 |
| 3. Nivel avanzado | 09-12 | 40 |
| 4. Producción | 13-16 | 40 |

Estado de cada semana: [`bootcamp/README.md`](bootcamp/README.md). Plan detallado:
[`docs/plan.md`](docs/plan.md).

## 🖥️ Equipo

- Ubuntu 24.04, o Windows 10/11 con WSL2
- 8 GB de RAM y 5 GB libres para empezar
- **Sin tarjeta gráfica**: desde la semana 06 se entrena en Google Colab gratuito

## 🚀 Inicio Rápido

```bash
mkdir -p ~/code
cd ~/code
git clone https://github.com/ergrato-dev/bc-yolo.git
```

Sigue con la [Semana 01](bootcamp/week-01-imagen_como_matriz_y_primera_inferencia/README.md). La instalación completa está en su práctica 01.

## 🛠️ Stack

YOLO26 (Ultralytics) · PyTorch · OpenCV · ONNX Runtime · FastAPI · PostgreSQL · Docker · uv · pnpm.
Versiones exactas y avisos de seguridad en [`docs/stack-versions.md`](docs/stack-versions.md).

## 📊 Metodología

- **Un solo proyecto** que crece cada semana, sobre el dominio que asigna el instructor
- **Teoría** 2,5 h, **prácticas** 4,5 h, **proyecto** 2,5 h, **autoevaluación** 0,5 h
- **Comprobación automática**: `./scripts/check_week.py 01` dice qué falta y dónde repasarlo

## 📄 Licencia

- **Contenido didáctico** (textos y diagramas): [CC BY-NC-SA 4.0](LICENSE)
- **Código** (`scripts/`, carpetas `starter/` y programas incluidos en las guías):
  [AGPL-3.0](LICENSE-CODE), la misma licencia de Ultralytics

## 🔗 Navegación

---

| ← Anterior | Siguiente → |
|:---|---:|
| — | [Plan detallado](docs/plan.md) |
