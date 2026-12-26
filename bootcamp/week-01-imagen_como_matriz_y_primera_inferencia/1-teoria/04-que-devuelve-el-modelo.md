# Qué devuelve el modelo

> El modelo siempre tiene muchas sospechas. Tú decides cuáles cuentan. Esa decisión se llama umbral y
> cambia por completo lo que ve tu usuario.

**Tiempo estimado**: 35 min

## 🎯 Objetivos

- Seguir el recorrido de una foto hasta sus cajas
- Leer el objeto `Results` de Ultralytics
- Explicar qué pasa al subir y al bajar el umbral
- Distinguir un acierto, un omitido y un falso

## 1. El recorrido

![Recorrido de una foto desde la entrada hasta las detecciones finales](../0-assets/04-recorrido-inferencia.svg)

1. **Preproceso**: los cinco cambios de la teoría anterior.
2. **Modelo**: calcula candidatos, cada uno con clase, caja y confianza.
3. **Filtro**: descarta los candidatos cuya confianza no llega al umbral.
4. **Postproceso**: devuelve las cajas a la escala de tu foto original.

Por el paso 4, las cajas que recibes ya están en píxeles de **tu** foto, no de la versión de 640.

## 2. El objeto Results

```python
result = model.predict("photos/bus.jpg", conf=0.25, verbose=False)[0]
```

`predict` devuelve una **lista**, con un resultado por foto. El `[0]` toma el primero. Lo que más usas:

| Expresión | Qué contiene | Ejemplo |
|---|---|---|
| `result.names` | Diccionario de número a nombre de clase | `{0: 'person', ..., 5: 'bus'}` |
| `result.boxes` | Todas las cajas | `len(result.boxes)` da `5` |
| `box.cls` | Número de la clase, como tensor | `int(box.cls)` da `5` |
| `box.conf` | Confianza, como tensor | `float(box.conf)` da `0.88` |
| `box.xyxy[0]` | Las dos esquinas de la caja | `x1, y1, x2, y2` |
| `result.plot()` | Copia de la foto con las cajas dibujadas, en BGR | Se guarda con `cv2.imwrite` |

Los valores son tensores. Conviértelos con `int()`, `float()` o `.tolist()` antes de guardarlos en
JSON: el módulo `json` no sabe escribir tensores y lanza `TypeError`.

## 3. El formato que guardas

Las semanas siguientes leen el archivo `detections.json` que crea tu proyecto. Por eso su forma es un
contrato:

```json
{
  "model": "models/yolo26n.pt",
  "confidence": 0.25,
  "images": [
    {
      "file": "bus.jpg",
      "width": 810,
      "height": 1080,
      "detections": [
        {"class_name": "bus", "confidence": 0.8806, "box": [0, 230, 803, 751]}
      ]
    }
  ]
}
```

- Una foto sin detecciones también aparece, con `"detections": []`. Si la omites, nadie sabrá si no
  había objetos o si la foto no se procesó.
- `box` son cuatro enteros en orden `x1, y1, x2, y2`.
- Se guardan el modelo y el umbral porque sin ellos el resultado no se puede repetir.

## 4. El umbral

El **umbral de confianza** (*confidence threshold*) es el mínimo que exiges. Estos son los resultados
reales de `yolo26n` con la foto del bus:

| Umbral | Detecciones | Qué ocurre |
|:--:|:--:|---|
| 0,05 | 9 | Aparecen una señal de pare, dos bolsos y una patineta con evidencia muy débil |
| 0,10 | 6 | Queda la señal de pare |
| 0,25 | 5 | Un bus y cuatro personas |
| 0,75 | 4 | Se pierde la persona cortada por el borde izquierdo |
| 0,90 | 0 | No queda nada, aunque el bus sigue ahí |

No existe un umbral correcto para todo. Depende de qué error cuesta más.

## 5. Tres resultados posibles

Compara lo que hay en la foto con lo que dijo el modelo:

| Resultado | Significa | Nombre técnico |
|---|---|---|
| **Acierto** | Había un objeto y lo encontró | *True positive* (TP) |
| **Omitido** | Había un objeto y no lo encontró | *False negative* (FN) |
| **Falso** | Marcó un objeto que no existe, o con la clase equivocada | *False positive* (FP) |

Subir el umbral quita falsos y agrega omitidos. Bajarlo hace lo contrario.

- **Alarma de incendio**: un omitido es grave. Umbral bajo.
- **Cobro automático**: un falso cobra a quien no debe. Umbral alto.

En la semana 07 conviertes esto en métricas.

## 🧯 Errores comunes

| Error | Consecuencia | Qué hacer |
|---|---|---|
| Subir el umbral hasta que "se vea limpio" | Pierdes objetos reales sin darte cuenta | Cuenta omitidos además de falsos |
| Elegir el umbral con una sola foto | No sirve para las demás | Usa varias fotos, con luz y distancia distintas |
| Guardar tensores en JSON | `TypeError` | Convierte con `float()` y `.tolist()` |

## ✅ Comprueba que lo entendiste

- [ ] Sé por qué `predict` necesita `[0]`
- [ ] Sé qué error aumenta cuando bajo el umbral
- [ ] Sé por qué se guarda una foto sin detecciones

---

| ← Anterior | Siguiente → |
|:---|---:|
| [De imagen a tensor](03-de-imagen-a-tensor.md) | [Licencias, privacidad y seguridad](05-licencias-privacidad-y-seguridad.md) |
