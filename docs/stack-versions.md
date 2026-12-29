# Versiones del stack

Última revisión: 2026-12-28.

## Reglas

1. Versión exacta. Nunca `latest` ni rangos abiertos.
2. Publicada hace 7 días o más. Puede ser la más reciente si cumple ese plazo.
3. Sin avisos de seguridad abiertos en [OSV](https://osv.dev/), o con el aviso analizado aquí.

## Fijadas

| Paquete | Versión | Publicada |
|---|---|:--:|
| uv | 0.13.17 | 2026-12-16 |
| Python | 3.13 | — |
| ultralytics | 8.4.248 | 2026-12-18 |
| torch (CPU) | 2.16.0 | 2026-12-17 |
| torchvision (CPU) | 0.29.2 | 2026-10-28 |
| torch y torchvision (CUDA 13.2, solo en Colab) | 2.16.0 y 0.29.2 | 2026-12-17 y 2026-10-28 |
| opencv-python | 5.1.0.95 | 2026-11-17 |
| numpy | 2.5.5 | 2026-11-15 |
| pillow | 13.0.0 | 2026-10-16 |
| psycopg y psycopg-binary | 3.3.10 | 2026-12-08 |
| clip (GitHub `ultralytics/CLIP`, commit `90b7aac`, solo en la semana 10) | 1.0 | 2026-12-21 |
| Label Studio (imagen `heartexlabs/label-studio`) | 1.23.2 | 2026-09-29 |
| PostgreSQL (imagen `postgres`) | 18.7-alpine3.24 | 2026-12-16 |

Docker se instala con los paquetes `docker.io` y `docker-compose-v2` de Ubuntu 24.04, que Ubuntu mantiene con sus
actualizaciones de seguridad. Label Studio debe ser 1.23.2 o posterior: las anteriores tienen avisos críticos.

Probadas juntas en Ubuntu 24.04, con CPU: instalación desde cero e inferencia. Los paquetes
indirectos están en el `uv.lock` de cada semana.

## Avisos de seguridad abiertos

| Aviso | Paquete | Gravedad | Análisis |
|---|---|:--:|---|
| [GHSA-rr9w-vmjp-9cg9](https://osv.dev/vulnerability/GHSA-rr9w-vmjp-9cg9) | pillow 13.0.0 | Moderada | Una división o módulo con `ImageMath` sobre una imagen manipulada puede cerrar el programa. No hay versión corregida al 2026-12-28. El bootcamp no usa `ImageMath`. Se revisa antes de cada semana |

## Modelos

| Archivo | Origen | SHA-256 |
|---|---|---|
| `yolo26n.pt` | Ultralytics, release `v8.4.0` de `assets` | `9b09cc8bf347f0fc8a5f7657480587f25db09b34bf33b0652110fb03a8ad4fef` |
| `yolo26s.pt` | Ultralytics, release `v8.4.0` de `assets` | `646f8bc3fe0a656803d95c294f7852321748cb29d13466a1af8862e2db384a1b` |
| `yoloe-26s-seg.pt` | Ultralytics, release `v8.4.0` de `assets` | `48f24206bc8680d60cbbfa296b0140da849669b9515058b72f5a945142df0654` |
| `mobileclip2_b.ts` | Apple, publicado en el release `v8.4.0` de `assets`. Licencia propia de Apple | `35d7f213e4d75f38514e4656ad3cb91158bd33e3805d8ac349f23b186f66982f` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Plan detallado](plan.md) | [Bootcamp YOLO con Python — Índice de semanas](../bootcamp/README.md) |
