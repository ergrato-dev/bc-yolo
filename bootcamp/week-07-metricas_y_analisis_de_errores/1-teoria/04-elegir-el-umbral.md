# Elegir el umbral

> El umbral correcto no está en el modelo. Está en lo que cuesta cada error.

**Tiempo estimado**: 20 min

## 🎯 Objetivos

- Poner un costo a cada tipo de error
- Encontrar el umbral más barato con una tabla
- Saber cuándo hay que volver a elegirlo

## 1. Pregunta por el costo

En la semana 01 elegiste un umbral con pocas fotos y a ojo. Ahora tienes conteos. Falta una pregunta que el modelo no puede
responder: **¿qué pasa cuando se equivoca?**

| Sistema | Un falso... | Un omitido... | Costo falso : omitido |
|---|---|---|:--:|
| Contar existencias | Sobra una unidad en la lista | Falta una unidad en la lista | 1 : 1 |
| Buscar extintores que faltan | Alguien va y mira | Queda un pasillo sin extintor | 1 : 10 |
| Cobro automático | Cobra algo que no se llevó | Regala un producto | 5 : 1 |

Los números no tienen que ser dinero ni ser exactos. Importa la **proporción**, y que la decida quien conoce el problema.

## 2. La cuenta

```text
costo = falsos × costo de un falso + omitidos × costo de un omitido
```

Con los conteos reales de las fotos difíciles:

| Umbral | Falsos | Omitidos | Costo 1 : 1 | Costo 1 : 5 |
|:--:|:--:|:--:|:--:|:--:|
| 0,15 | 18 | 16 | 34 | **98** |
| 0,25 | 8 | 19 | 27 | 103 |
| 0,45 | 1 | 24 | **25** | 121 |
| 0,60 | 0 | 28 | 28 | 140 |

El mismo modelo y las mismas fotos: el mejor umbral es 0,45 en un caso y 0,15 en el otro.

## 3. Los empates

A veces varios umbrales cuestan lo mismo. Con un modelo muy bueno, por ejemplo, todos entre 0,05 y 0,90 dan cero errores.
Conviene **el del medio**: con fotos nuevas las confianzas suben o bajan un poco, y el del medio deja margen a los dos lados.

## 4. Límites

- **Val es pequeño.** Con 37 objetos, una diferencia de uno o dos errores es azar. Si dos umbrales vecinos casi empatan,
  cualquiera sirve.
- **Elegir con val infla un poco el resultado**, igual que elegir la época. La medida imparcial sale de test, al final del
  bootcamp.
- **El umbral pertenece a un modelo.** Al entrenar otro, se elige de nuevo: sus confianzas son distintas.
- **También pertenece a unas condiciones.** El umbral de las fotos claras no es el de las oscuras.

## 🧯 Errores comunes

| Idea | Por qué es un error |
|---|---|
| "0,25 es el valor recomendado" | Es el valor inicial de Ultralytics. No sabe nada de tu problema |
| "Elijo el F1 más alto" | Vale solo si los dos errores cuestan igual |
| "Pongo costos hasta que salga el umbral que me gusta" | Los costos se escriben **antes** de mirar la tabla |

## ✅ Comprueba que lo entendiste

- [ ] Escribí los dos costos de mi dominio y puedo defenderlos
- [ ] Calculo el costo de una fila de la tabla
- [ ] Digo qué hago con el umbral cuando cambio de modelo

---

| ← Anterior | Siguiente → |
|:---|---:|
| [La curva y el AP](03-la-curva-y-el-ap.md) | [Leer los errores](05-leer-los-errores.md) |
