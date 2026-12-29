# Experimentos que responden algo

> Cambiar tres cosas y ver que la nota sube no te dice cuál sirvió. Ni siquiera te dice que alguna sirvió.

**Tiempo estimado**: 25 min

## 🎯 Objetivos

- Escribir una hipótesis que se pueda desmentir
- Diseñar una ablación
- Decidir cuántas semillas necesitas

## 1. Empieza por un error, no por una opción

Hay más de veinte opciones para cambiar. Si pruebas al azar, alguna subirá la nota por suerte. El orden correcto es el inverso:

1. **Problema**: el modelo pierde objetos cuando hay poca luz. Lo viste en la semana 07.
2. **Causa posible**: al entrenar, las fotos solo se oscurecen hasta 0,6 veces su brillo. Las de `hard` tienen 0,35.
3. **Cambio**: `hsv_v=0.8`, que las oscurece hasta 0,2.
4. **Hipótesis**: sube la nota en `hard` y no baja en `v1`.

La hipótesis se escribe **antes** de entrenar y dice dónde vas a mirar. Si puede salir falsa, es un experimento. "A ver qué pasa" no lo es.

## 2. Una cosa cada vez

La **referencia** (*baseline*) es el entrenamiento sin cambios. Cada experimento cambia una sola opción respecto a ella:

| Experimento | Cambia | Pregunta |
|---|---|---|
| `base` | Nada | ¿De dónde parto? |
| `light` | `hsv_v=0.8` | ¿Ayuda ver fotos más oscuras? |
| `no_mosaic` | `mosaic=0` | ¿Cuánto aporta el mosaico? |

El tercero es una **ablación**: quitar una pieza y medir cuánto se pierde. Ya hiciste una en la semana 08, cuando le quitaste el cuello al
mini-detector. Sirve para saber si algo que ya usas se gana su lugar.

Si dos cambios ayudan por separado, probarlos juntos es otro experimento. Sus mejoras no siempre se suman.

## 3. Varias semillas

En la semana 08 viste que el ganador cambiaba con la semilla. Por eso cada experimento se repite, **todos con las mismas semillas**.

Cuantas más, mejor sabes cuánto mueve la suerte. Pero cada una cuesta:

```text
entrenamientos = experimentos × semillas
        9      =      3       ×     3
```

Con tres semillas por experimento tienes una media y un rango. Con dos, una pista. Con una, una anécdota.

El orden también importa. Se entrenan todos los experimentos con la semilla 0, después todos con la 1. Si Colab te corta, tienes rondas
completas para comparar y no diez repeticiones de lo mismo.

## 4. El plan va en un archivo

```toml
seeds = [0, 1, 2]

[[experiments]]
name = "light"
hypothesis = "Ver fotos más oscuras al entrenar sube la nota en hard"
changes = { hsv_v = 0.8 }
```

El archivo va a git antes de entrenar. Queda fechado qué ibas a probar y qué esperabas, y después no puedes recordar otra cosa. El
programa lo lee, así que tampoco puedes equivocarte al copiar una opción.

## 5. Qué se anota

De cada entrenamiento: experimento, semilla, huella del dataset, huella de los pesos y notas. Con eso puedes responder meses después de
qué modelo salió un número. **También se anotan los que salen mal.** Si solo guardas los buenos, repetirás los malos.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "Cambio luz, mosaico y épocas a la vez y ahorro tiempo" | Si mejora, no sabes por cuál. Si no, quizá uno ayudó y otro lo tapó |
| "No repito base, ya tengo v1" | Es una sola semilla: no sabes cuánto varía tu referencia |
| "Pruebo semillas hasta que funcione" | Estás eligiendo la suerte, no la opción |

## ✅ Comprueba que lo entendiste

- [ ] Escribo una hipótesis que parte de un error de mi `error_report.md`
- [ ] Calculo cuántos entrenamientos son 4 experimentos con 3 semillas (respuesta: 12)
- [ ] Explico qué mide una ablación

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Hiperparámetros](02-hiperparametros.md) | [Tablas y SQL](04-tablas-y-sql.md) |
