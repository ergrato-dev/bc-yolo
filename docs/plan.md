# Plan detallado

16 semanas de 10 horas. Cada semana tiene un tema central y deja una pieza nueva del proyecto.

## Fase 1 — Fundamentos

| Semana | Tema | Contenido | Entrega del proyecto |
|:--:|---|---|---|
| 01 | La imagen como matriz y tu primera inferencia | uv, píxeles, tensores, inferencia, umbral, licencia y privacidad | Detector base y ficha del dominio |
| 02 | OpenCV, geometría y video | Letterbox, formatos de coordenadas, lectura de video y cámara | Visor de detecciones para imagen y video |
| 03 | Redes neuronales con PyTorch | Neurona, gradiente, función de pérdida y ciclo de entrenamiento | Clasificador base de recortes del dominio |
| 04 | CNN y detección por dentro | Convolución, campo receptivo, IoU y NMS programados con pruebas | Módulo `boxes` probado |

## Fase 2 — Datos y entrenamiento

| Semana | Tema | Contenido | Entrega del proyecto |
|:--:|---|---|---|
| 05 | Captura, privacidad y etiquetado | Label Studio en Docker, formato YOLO, particiones sin fuga | Dataset v1 con guía de etiquetado |
| 06 | Transfer learning y primer entrenamiento | Entrenar en Colab, leer curvas, reanudar tras un corte; anexo opcional de RunPod | Modelo v1 reproducible |
| 07 | Métricas y análisis de errores | Precision, recall, AP y mAP calculados a mano; elección del umbral | Informe de errores del modelo v1 |
| 08 | Arquitectura de YOLO | Backbone, neck, head, pérdida y asignación; mini-detector en PyTorch | Comparación entre nano y small |

## Fase 3 — Nivel avanzado

| Semana | Tema | Contenido | Entrega del proyecto |
|:--:|---|---|---|
| 09 | Aumento de datos, hiperparámetros y experimentos | Ablation y registro de experimentos en PostgreSQL | Tabla de experimentos y modelo v2 |
| 10 | Mejorar los datos | Desbalance, objetos pequeños, mosaicos, vocabulario abierto y active learning | Dataset v2 con mejora medida |
| 11 | Segmentación, pose, cajas orientadas y transformers | Un caso por tarea; comparación con RT-DETR y sus licencias | Decisión justificada de tarea y modelo |
| 12 | Tracking y analítica de video | Identidades, cruce de línea, permanencia y errores de ID | Conteo en video del dominio |

## Fase 4 — Producción

| Semana | Tema | Contenido | Entrega del proyecto |
|:--:|---|---|---|
| 13 | ONNX, cuantización y rendimiento | Inferencia sin Ultralytics, INT8, latencia y pérdida de mAP | Modelo optimizado con benchmark |
| 14 | Servicio completo | FastAPI, PostgreSQL y web con pnpm en Docker (Ubuntu 24.04) | API y web con Compose |
| 15 | MLOps y seguridad | CI con umbral de mAP, versiones de modelos, drift y rollback | Pipeline y plan de monitoreo |
| 16 | Capstone | Prueba con datos nunca vistos, model card y defensa | Sistema completo defendido |
## Dónde se trabaja

| Semanas | Dónde | Por qué |
|---|---|---|
| 01-05 | Equipo propio, solo CPU | Inferir y etiquetar no necesita tarjeta gráfica |
| 06-11 | Google Colab para entrenar; lo demás, en el equipo propio | GPU gratuita, sin garantía de disponibilidad y con sesiones que se cortan |
| 12-16 | Equipo propio con Docker | Colab no sirve para montar servicios |

RunPod se explica como anexo opcional de pago. Ninguna entrega lo exige.

## Fuera de alcance

Jetson y TensorRT, porque exigen hardware NVIDIA propio; entrenamiento con varias GPU; visión 3D.

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Inicio](../README.md) | [Versiones del stack](stack-versions.md) |
