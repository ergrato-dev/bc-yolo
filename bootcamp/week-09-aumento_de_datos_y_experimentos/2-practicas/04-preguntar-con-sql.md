# Práctica 04 — Preguntar con SQL

> Ya conoces estas notas: son las de la semana 08. Así puedes comprobar si la consulta dice la verdad.

**Tiempo estimado**: 45 min

## 🎯 Qué vas a conseguir

- Leer y cambiar consultas con `WHERE`, `JOIN` y `GROUP BY`
- Una transacción que se deshace sin dejar rastro

## 📋 Antes de empezar

- Termina la [práctica 03](03-postgresql-en-docker.md)

## Paso 1: Ejecutar el archivo de práctica

**Por qué un archivo**: contiene datos de ejemplo y no debe ensuciar tu registro. Empieza con `BEGIN` y termina con `ROLLBACK`: PostgreSQL
hace todo y después lo deshace.

```bash
cd ~/code/vision/tracking
docker compose exec -T db psql -U vision -d vision -q -v ON_ERROR_STOP=1 < practice.sql
```

Salen cinco resultados. Los siguientes pasos los explican. Ten `practice.sql` abierto en tu editor.

## Paso 2: Una tabla

```sql
SELECT name, hypothesis FROM experiment ORDER BY name;

SELECT run_id, map50_95 FROM evaluation WHERE map50_95 < 0.95 ORDER BY map50_95;
```

```text
name  |       hypothesi

|       hypothesi
```

La segunda dice que el entrenamiento 3 sacó 0,785. ¿De qué modelo es? Esa tabla no lo sabe. Tus números de `run_id` pueden ser otros:
PostgreSQL no reutiliza los que ya entregó, ni siquiera después de un `ROLLBACK`.

## Paso 3: Unir

```sql
SELECT experiment.name, run.seed, evaluation.map50_95
FROM evaluation
JOIN run ON run.id = evaluation.run_id
JOIN experiment ON experiment.id = run.experiment_id
ORDER BY experiment.name, run.seed;
```

```text
|       hypothesi
```

Léela desde `FROM`: empieza en las notas, busca el entrenamiento de cada una y después el experimento de ese entrenamiento.

## Paso 4: Agrupar

```sql
SELECT experiment.name, count(*) AS runs, round(avg(evaluation.map50_95), 3) AS mean,
       min(evaluation.map50_95) AS low, max(evaluation.map50_95) AS high
FROM evaluation
JOIN run ON run.id = evaluation.run_id
JOIN experiment ON experiment.id = run.experiment_id
GROUP BY experiment.name
ORDER BY mean DESC;
```

```text
hypothesi
```

**Comprueba a mano** la media de nano: (0,976 + 0,936) / 2 = 0,956.

Mira `low` y `high`. El peor small está por debajo del peor nano, y el mejor small, por encima del mejor nano. Los rangos se cruzan: la
media dice que gana nano, pero estos cuatro entrenamientos no lo demuestran.

## Paso 5: Cambiar las consultas

Escribe en papel qué esperas antes de ejecutar cada cambio. Edita `practice.sql` y repite el comando del paso 1:

1. En la consulta 2, cambia la condición para ver solo las notas de 0,95 o más. ¿Cuántas filas salen?
2. En la consulta 4, agrega `WHERE run.seed = 0` entre el último `JOIN` y `GROUP BY`. ¿Quién gana ahora?
3. En la consulta 4, agrega la columna `max(evaluation.map50_95) - min(evaluation.map50_95) AS spread`. ¿Qué modelo depende más de la
   suerte?

Respuestas: 2 filas; nano, con 0,976 contra 0,785; small, con 0,208 contra 0,040.

El segundo cambio es una advertencia: **con una sola semilla la consulta funciona igual de bien y la conclusión no vale nada**. SQL
resume lo que le des.

## Paso 6: Comprobar que no quedó nada

La consulta 5 va después del `ROLLBACK`:

```text
hypothesis
```

Tus tablas siguen vacías. En el proyecto las llenas con entrenamientos de verdad.

## Paso 7: Guardar tu trabajo

```bash
cd ~/code/vision
git add tracking/practice.sql
git commit -m "docs: practice SQL queries"
git status --short
```

## ✅ Resultado

- [ ] Leo una consulta con dos `JOIN` empezando por `FROM`
- [ ] Acerté al menos dos de las tres predicciones del paso 5
- [ ] Explico por qué mis tablas siguen vacías

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `syntax error at or near "WHERE"` | `WHERE` quedó después de `GROUP BY` | Va entre el último `JOIN` y `GROUP BY` |
| `duplicate key value violates unique constraint` | Cambiaste `ROLLBACK` por `COMMIT` y repetiste | Borra los datos: `TRUNCATE experiment, run, evaluation` |
| `service "db" is not running` | El contenedor está detenido | `cd ~/code/vision/tracking && docker compose up -d --wait` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 03 — PostgreSQL en Docker](03-postgresql-en-docker.md) | [Proyecto — Un modelo v2 con pruebas](../3-proyecto/README.md) |
