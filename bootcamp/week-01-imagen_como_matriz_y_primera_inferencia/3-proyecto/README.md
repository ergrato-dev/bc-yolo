# Proyecto — Detector base de tu dominio

> Desde hoy construyes un solo sistema durante 16 semanas. Esta entrega define qué debe ver y mide qué
> tan lejos está el modelo sin entrenar.

**Tiempo estimado**: 2 h 30 min

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## 🎯 Objetivo

Un programa, `detect.py`, que procesa una carpeta de fotos de tu dominio y guarda las detecciones en
un formato fijo, junto con una ficha del dominio y un informe con los fallos encontrados.

**El dominio lo asigna tu instructor.** Es el mismo que usas en tus demás actividades de formación. Aquí
no trabajas con sus tablas ni con su software, sino con **los objetos físicos que se pueden fotografiar
en ese lugar**:

| Dominio | Objetos posibles |
|---|---|
| Panadería | pan, bandeja, bolsa |
| Ferretería | martillo, tornillo, cinta métrica |
| Soporte técnico | teclado, mouse, cable |

Si tu dominio es un servicio sin objetos evidentes, piensa en qué hay sobre el escritorio o el mostrador
de quien lo atiende. No necesitas ir al sitio: sirven los mismos objetos en tu casa.

Si estudias por tu cuenta, elige un lugar con objetos que
puedas fotografiar sin personas: tu cocina, un taller o una biblioteca.

## 📦 Qué añade esta semana

| Archivo | Qué es | Quién lo usa después |
|---|---|---|
| `domain.toml` | Clases, usuario, fuente de las fotos y riesgos | Semana 05: guía de etiquetado |
| `detect.py` | Detecta en toda una carpeta | Semana 02: se amplía a video |
| `output/detections.json` | Resultado en un formato fijo | Semana 07: cálculo de métricas |
| `report.md` | Conteo a mano de la primera medición | Semana 06: comparación con tu modelo entrenado |

## ✅ Requisitos verificables

- El entorno coincide con uv.lock
- Ultralytics no envía estadísticas de uso
- El archivo del modelo es el original
- domain.toml está completo y declara entre 2 y 5 clases
- photos/domain tiene al menos 10 fotos JPG o PNG
- detect.py no tiene TODO pendientes
- detect.py procesa photos/domain sin errores
- detections.json tiene una entrada válida por foto
- output tiene una copia anotada de cada foto
- detect.py rechaza un umbral fuera de 0 a 1
- report.md tiene una fila por foto y ningún PENDIENTE

## 🚦 Paso a paso

### Paso 1: Copiar los archivos iniciales

```bash
cd ~/code/vision
STARTER=~/code/bc-yolo/bootcamp/week-01-imagen_como_matriz_y_primera_inferencia/3-proyecto/starter
cp "$STARTER/detect.py" "$STARTER/domain.toml" "$STARTER/report.md" .
```

### Paso 2: Completar la ficha (TODO 1)

Abre `domain.toml`. TOML es un formato de texto con parejas `clave = "valor"`. Reemplaza cada
`PENDIENTE` y borra la línea del `TODO`.

- Elige entre 2 y 5 clases. **Al menos una debe existir en COCO**, para poder medir algo esta semana,
  y al menos una no debería existir, para tener algo que entrenar en la semana 06.
- Escribe `coco_name` exactamente como salió en el paso 5 de la práctica 03. Si COCO no la tiene, deja
  `""`.

Ejemplo de una clase completa:

```toml
[[classes]]
name = "taza"
coco_name = "cup"
```

### Paso 3: Tomar las fotos

Toma **al menos 10 fotos** y guárdalas en `~/code/vision/photos/domain`:

- En JPG o PNG. Si tu iPhone guarda HEIC, ve a **Ajustes > Cámara > Formatos** y elige **El más
  compatible**.
- Variadas: cerca y lejos, con mucha y poca luz, un objeto y varios juntos.
- Sin personas, placas, documentos ni pantallas con datos.
- Con la ubicación de la cámara desactivada.
- Con nombres simples y sin espacios: `mesa_01.jpg`.

En Windows, este comando abre la carpeta para que arrastres las fotos:

```bash
cd ~/code/vision
explorer.exe photos\\domain
```

### Paso 4: Completar detect.py

Abre `detect.py`. La función `main` ya lee los argumentos y escribe el JSON. Completa los TODO en
orden y borra cada `raise NotImplementedError`:

| TODO | Función | Te ayuda |
|:--:|---|---|
| 2 | `confidence_value` | `float("abc")` lanza `ValueError`: captúralo con `try` y `except` |
| 3 | `find_images` | `path.suffix` da la extensión, como `.JPG`. Ordena con `sorted` |
| 4 | `to_records` | Práctica 03, paso 3, y teoría 04, sección 3 |
| 5 | Ciclo de `main` | Práctica 02, paso 1, y práctica 03, paso 3 |

Prueba:

```bash
cd ~/code/vision
uv run python detect.py photos/domain --conf 0.25
# 10 fotos procesadas. Resultado en output/detections.json
uv run python detect.py photos/domain --conf 1.5
# usage: detect.py [-h] [--conf CONF] folder
# detect.py: error: argument --conf: 1.5 no está entre 0 y 1
```

### Paso 5: Escribir el informe

Abre cada foto de `output/` y completa `report.md` con **una fila por foto**. El nombre va tal cual,
con su extensión. Cuenta solo las clases de tu ficha:

- **Objetos reales**: los que ves tú.
- **Aciertos, omitidos y falsos**: como en la práctica 04, paso 5.
- **Qué explica el fallo**: algo observable, como "lejos, ocupa pocos píxeles" o "la clase no existe
  en COCO". Si no lo sabes, escribe "no lo sé".

En la conclusión responde en tres o cuatro frases: qué clase funciona mejor, qué fallo se repite más y
qué error es más grave para tu usuario.

**Un informe con muchos fallos es una buena entrega.** El modelo no se entrenó para tu dominio.

### Paso 6: Comprobar y guardar

```bash
cd ~/code/bc-yolo
./scripts/check_week.py 01
# ...
# 11/11 comprobaciones superadas.
```

```bash
cd ~/code/vision
git add detect.py domain.toml report.md
git commit -m "feat: add baseline detector for my domain"
git status --short
```

La última orden no imprime nada: ninguna foto quedó pendiente de subir.

## 🎨 Criterios de calidad

Lo que la comprobación automática no ve:

- Los conteos son honestos y cuadran: aciertos + omitidos = objetos reales.
- Las fotos son variadas, no diez versiones de la misma.
- Los mensajes de error dicen qué archivo falló.
- `problem` describe una decisión de una persona, no una tecnología.

## 💡 Adaptación a tu dominio

| Si tu dominio tiene... | Ten en cuenta |
|---|---|
| Objetos muy pequeños | Toma algunas fotos de cerca: ya viste que el tamaño importa |
| Objetos que COCO no conoce | Es lo esperado: regístralos como omitidos |
| Objetos amontonados | Anota cuántos quedan tapados: será un problema en la semana 05 |
| Personas trabajando cerca | Fotografía sin ellas o en otro horario |

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| `Object of type Tensor is not JSON serializable` | Guardaste un tensor | `float()`, `round()` o `.tolist()` |
| `No hay fotos JPG o PNG` | Son HEIC, o comparaste sin pasar a minúsculas | Convierte el formato o usa `.lower()` |
| `tomllib.TOMLDecodeError` | Falta una comilla en `domain.toml` | Revisa la línea que indica el error |
| Falla la fila del informe | El nombre no coincide | Copia el nombre exacto, con extensión y mayúsculas |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 04 — Umbral y casos difíciles](../2-practicas/04-umbral-y-casos-dificiles.md) | [Rúbrica de evaluación — Semana 01](../rubrica-evaluacion.md) |
