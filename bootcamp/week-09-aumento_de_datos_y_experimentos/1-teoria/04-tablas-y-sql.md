# Tablas y SQL

> Nueve entrenamientos dejan nueve carpetas. Una base de datos responde en una línea cuál fue mejor, y no te deja guardar disparates.

**Tiempo estimado**: 30 min

## 🎯 Objetivos

- Repartir los datos de los experimentos en tablas
- Leer una consulta con `JOIN` y `GROUP BY`
- Explicar qué impide cada restricción

## 1. Por qué no un archivo

Podrías anotar todo en una hoja de cálculo. Funciona hasta que escribes `ligth` en vez de `light`, repites una fila o pierdes de vista
qué modelo dio esa nota. Una **base de datos** guarda la información en tablas con reglas, y rechaza lo que no las cumple.

**PostgreSQL** es el programa que administra las tablas. **SQL** es el lenguaje con el que le preguntas. Ya usaste PostgreSQL sin verlo:
Label Studio guarda ahí tus cajas.

## 2. Tres tablas

Una **tabla** tiene columnas con un tipo fijo y una fila por cada cosa. ¿Cuántas cosas distintas hay aquí?

![Las tablas experiment, run y evaluation](../0-assets/02-tablas.svg)

| Tabla | Una fila es... | Ejemplo |
|---|---|---|
| `experiment` | Una idea | "Ver fotos más oscuras ayuda" |
| `run` | Un entrenamiento de esa idea | La idea anterior, con la semilla 1 |
| `evaluation` | La nota de ese entrenamiento en unas fotos | Ese modelo, en `hard` |

Con una sola tabla repetirías la hipótesis en cada nota. Si la corriges en una fila y olvidas otra, ya no sabes cuál vale. **Cada dato se
escribe en un solo lugar.**

## 3. Cómo se conectan

- **Clave primaria** (`PRIMARY KEY`): lo que identifica una fila. No se repite.
- **Clave foránea** (`REFERENCES`): una columna que guarda la clave de otra tabla. `run.experiment_id` dice de qué experimento es.

Otras reglas que usas:

| Regla | Qué impide |
|---|---|
| `NOT NULL` | Dejar el dato vacío |
| `UNIQUE (experiment_id, seed)` | Registrar dos veces la misma semilla de un experimento |
| `CHECK (map50 BETWEEN 0 AND 1)` | Guardar un 98 donde va 0,98 |
| `REFERENCES` | Un entrenamiento de un experimento que no existe |

Las reglas valen para cualquier programa que escriba en la base, también para el que tiene un error.

## 4. Preguntar

```sql
SELECT name, hypothesis FROM experiment ORDER BY name;
```

Se lee casi como una frase: trae estas columnas, de esta tabla, en este orden. `WHERE` deja solo las filas que cumplen una condición.

**`JOIN`** une filas de dos tablas que comparten una clave:

```sql
SELECT experiment.name, run.seed
FROM run
JOIN experiment ON experiment.id = run.experiment_id;
```

Por cada entrenamiento, busca el experimento cuyo `id` coincide y pega sus columnas. En Python sería buscar en un diccionario.

**`GROUP BY`** junta las filas que comparten un valor y devuelve una por grupo. Necesita una función que resuma:

| Función | Devuelve |
|---|---|
| `count(*)` | Cuántas filas hay |
| `avg(x)` | El promedio |
| `min(x)` y `max(x)` | El menor y el mayor |

Con las notas de la semana 08 en `hard`:

| Antes de agrupar | | Después | | |
|---|:--:|---|:--:|:--:|
| nano, semilla 0 | 0,976 | nano | avg 0,956 | min 0,936 |
| nano, semilla 1 | 0,936 | | | |
| small, semilla 0 | 0,785 | small | avg 0,889 | min 0,785 |
| small, semilla 1 | 0,993 | | | |

## 5. Todo o nada

Una **transacción** agrupa varias órdenes. `BEGIN` la abre. `COMMIT` guarda todo y `ROLLBACK` deshace todo. Si registras nueve
entrenamientos y el séptimo falla, no quedan seis a medias.

## 6. Nunca pegues textos en una consulta

En Python, los valores van aparte:

```python
connection.execute("SELECT id FROM experiment WHERE name = %s", (name,))
```

Si escribieras `f"... WHERE name = '{name}'"`, un nombre con una comilla rompe la consulta. Alguien con mala intención puede escribir ahí
su propia orden y borrar tus tablas. Se llama **inyección de SQL**. Con `%s`, PostgreSQL recibe el valor como dato, nunca como orden.

## 7. La base se explica sola

```sql
COMMENT ON COLUMN run.seed IS 'Semilla del entrenamiento, 0 o mayor';
```

La descripción vive dentro de la base, así que no se separa de ella. En seis meses, quien abra la tabla sabrá qué guarda cada columna.

## 🧯 Errores comunes

| Síntoma | Causa | Solución |
|---|---|---|
| Salen muchas más filas de las que hay | `JOIN` sin la condición correcta en `ON` | Une la clave foránea con su clave primaria |
| `must appear in the GROUP BY clause` | Pides una columna sin resumir ni agrupar | Agrégala a `GROUP BY` o usa `min`, `max` o `avg` |
| `violates foreign key constraint` | La fila a la que apunta no existe | Crea primero el experimento |

## ✅ Comprueba que lo entendiste

- [ ] Digo qué representa una fila de cada tabla
- [ ] Explico por qué la hipótesis no va en `run`
- [ ] Sé cuántas filas devuelve la consulta agrupada del ejemplo (respuesta: 2)

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Experimentos que responden algo](03-experimentos-que-responden-algo.md) | [Decidir sin engañarte](05-decidir-sin-enganarte.md) |
