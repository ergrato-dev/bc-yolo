# Guía de autoría — bc-yolo

Fuente única de cómo se escribe el contenido. El plan está en [`docs/plan.md`](docs/plan.md).

## Alumno

Sabe Python y nada más. No des por sabidos terminal, git, Docker, SQL, álgebra ni redes neuronales:
explica cada término la primera vez que aparece y cada comando antes de usarlo.

## Estructura de una semana

```text
week-NN-tema_principal/
├── README.md               objetivos, contenidos, tiempos y entregables
├── rubrica-evaluacion.md
├── checks.json             lo lee scripts/check_week.py
├── 0-assets/               SVG
├── 1-teoria/               NN-tema.md
├── 2-practicas/            NN-titulo.md
├── 3-proyecto/README.md y starter/
├── 4-recursos/{ebooks-free,videografia,webgrafia}/README.md
└── 5-glosario/README.md
```

## Reglas

- **Idioma**: español con tuteo, nunca voseo. Código, archivos de código y commits, en inglés.
- **Prácticas**: cada paso dice por qué, da el comando completo y termina en una verificación. Las
  salidas mostradas son reales: ejecuta el código antes de publicarlo.
- **Comandos**: cada bloque empieza con `cd` a una ruta absoluta.
- **Comentarios**: qué, para qué o impacto, solo si el código no lo muestra. Sin repetir.
- **SVG**: los que el tema necesite. Fondo `#0d1117`, sin degradados, fuentes sans-serif, con `<title>`.
- **Navegación**: todo documento termina con la tabla `← Anterior | Siguiente →`.
- **Herramientas**: uv, pnpm, PostgreSQL y Docker con `ubuntu:24.04`. Versiones según
  [`docs/stack-versions.md`](docs/stack-versions.md).
- **Base de datos**: toda tabla y columna lleva `COMMENT ON`.
- **Soluciones**: ninguna en este repo. No existe carpeta `solution/`.
- **Dominios**: los asigna el instructor. Aquí no se publica ningún catálogo.
- **Privacidad**: ninguna foto de aprendices ni datasets en el repo.

## Al cerrar una semana

1. `./scripts/check_repo.py` sin errores
2. Estado ✅ y enlaces, en número y título, en `bootcamp/README.md`
3. Avisos de seguridad revisados en `docs/stack-versions.md`
4. Commit y push

<!-- uso-ia:inicio -->
## Uso de IA e integridad académica

- Toda semana nueva lleva el aviso de uso de IA en el proyecto y en la rúbrica, antes del primer `##`.
  Copia el bloque `uso-ia` de una semana existente y ajusta los enlaces.
- La norma está en `docs/uso-de-ia.md`. No la contradigas en enunciados ni rúbricas.
<!-- uso-ia:fin -->
