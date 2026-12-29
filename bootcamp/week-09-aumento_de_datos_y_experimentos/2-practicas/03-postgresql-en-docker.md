# Práctica 03 — PostgreSQL en Docker

> Mientras los experimentos entrenan, preparas el lugar donde van a quedar registrados.

**Tiempo estimado**: 45 min

## 🎯 Qué vas a conseguir

- Una base de datos local a la que solo entra tu equipo
- Tres tablas con sus reglas y sus descripciones
- `test_schema.py`, que avisa si falta una descripción

## 📋 Antes de empezar

- Lanza los experimentos de la [práctica 02](02-lanzar-los-experimentos.md): no hace falta que hayan terminado
- Lee [Tablas y SQL](../1-teoria/04-tablas-y-sql.md)
- Docker ya está instalado desde la semana 05

## Paso 1: Copiar los archivos

```bash
cd ~/code/vision
mkdir -p tracking
cp ~/code/bc-yolo/bootcamp/week-09-aumento_de_datos_y_experimentos/3-proyecto/starter/tracking/* tracking/
ls tracking
# compose.yaml  practice.sql  schema.sql
```

Abre `tracking/compose.yaml` y compáralo con el de la semana 05. Cambian dos cosas:

- `127.0.0.1:5433:5432` publica la base en tu equipo, porque tu programa de Python corre fuera de Docker. En la semana 05 no hacía falta.
- El primer número es 5433 y no 5432, que es el habitual, por si ya tienes otro PostgreSQL.

## Paso 2: Crear las claves

**Por qué**: Compose las usa para crear la base, y Python, para entrar. Están en un solo archivo, que git ignora.

```bash
cd ~/code/vision
echo 'tracking/.env' >> .gitignore
test -e tracking/.env || {
  echo "PGHOST=127.0.0.1"
  echo "PGPORT=5433"
  echo "PGDATABASE=vision"
  echo "PGUSER=vision"
  echo "PGPASSWORD=$(openssl rand -hex 24)"
} > tracking/.env
chmod 600 tracking/.env
git check-ignore tracking/.env
# tracking/.env
```

Los nombres que empiezan por `PG` son los que PostgreSQL busca por su cuenta. Así tu código no contiene ni la dirección ni la clave.

## Paso 3: Levantar la base

```bash
cd ~/code/vision/tracking
docker compose up -d --wait
docker compose ps --format 'table {{.Service}}\t{{.State}}\t{{.Ports}}'
# SERVICE   STATE     PORTS
# db        running   127.0.0.1:5433->5432/tcp
```

`--wait` no devuelve la terminal hasta que la base responde. **Verifica** que `PORTS` empiece por `127.0.0.1`.

## Paso 4: Crear las tablas

Abre `tracking/schema.sql` y léelo entero. Busca:

1. Las tres tablas y la columna que conecta cada una con la anterior.
2. `GENERATED ALWAYS AS IDENTITY`: PostgreSQL pone el número, no tú.
3. `CHECK (dataset_sha256 ~ '^[0-9a-f]{64}$')`: una huella tiene exactamente 64 caracteres hexadecimales.
4. Un `COMMENT` por cada tabla y por cada columna.

`psql` es el programa de terminal de PostgreSQL. Ya viene dentro del contenedor:

```bash
cd ~/code/vision/tracking
docker compose exec -T db psql -U vision -d vision -v ON_ERROR_STOP=1 < schema.sql
# BEGIN
# CREATE TABLE
# CREATE TABLE
# CREATE TABLE
# COMMENT
# ...
# COMMIT
```

- `exec` ejecuta un programa en el contenedor que ya está corriendo.
- `< schema.sql` le entrega el archivo como si lo escribieras. `-T` hace falta para eso.
- `ON_ERROR_STOP=1` se detiene en el primer error. Como todo va dentro de `BEGIN` y `COMMIT`, no quedan tablas a medias.

**Verifica**:

```bash
cd ~/code/vision/tracking
docker compose exec -T db psql -U vision -d vision -c '\d+ run'
```

Ves las columnas, sus descripciones y las reglas al final.

## Paso 5: Intentar romperla

**Por qué**: una regla que nunca viste actuar es una suposición. Intenta registrar un entrenamiento de un experimento que no existe:

```bash
cd ~/code/vision/tracking
docker compose exec -T db psql -U vision -d vision -c "
INSERT INTO run (experiment_id, seed, epochs_run, dataset_sha256, weights_sha256, device)
VALUES (999, 0, 50, repeat('a', 64), repeat('b', 64), 'cpu')"
# ERROR:  insert or update on table "run" violates foreign key constraint "run_experiment_id_fkey"
# DETAIL:  Key (experiment_id)=(999) is not present in table "experiment".
```

Cambia `repeat('a', 64)` por `'abc'` y repite. Ahora se queja otra regla, `run_dataset_sha256_check`.

## Paso 6: Conectar Python

**psycopg** es el paquete con el que Python habla con PostgreSQL. `[binary]` trae la parte que habría que compilar:

```bash
cd ~/code/vision
uv add 'psycopg[binary]==3.3.10'
```

Crea `test_schema.py`:

```python
"""Falla si una tabla o una columna de la base de datos no tiene descripción."""

import psycopg

MISSING = """
SELECT c.relname || COALESCE('.' || a.attname, '')
FROM pg_class c
LEFT JOIN LATERAL (
    SELECT 0 AS attnum, NULL AS attname
    UNION ALL
    SELECT attnum, attname FROM pg_attribute WHERE attrelid = c.oid AND attnum > 0 AND NOT attisdropped
) a ON true
WHERE c.relkind = 'r' AND c.relnamespace = 'public'::regnamespace
  AND col_description(c.oid, a.attnum) IS NULL AND (a.attnum > 0 OR obj_description(c.oid, 'pg_class') IS NULL)
ORDER BY 1
"""

with psycopg.connect() as connection:
    tables = connection.execute("SELECT count(*) FROM pg_tables WHERE schemaname = 'public'").fetchone()[0]
    missing = [row[0] for row in connection.execute(MISSING)]
assert tables, "no hay tablas: falta aplicar tracking/schema.sql"
assert not missing, f"sin descripción: {', '.join(missing)}"
print(f"{tables} tablas, todas con descripción")
```

La consulta lee el **catálogo**, las tablas en las que PostgreSQL describe sus propias tablas. No hace falta que la memorices: importa qué
comprueba. `psycopg.connect()` va sin datos porque los toma de las variables `PG...`.

`--env-file` carga esas variables solo para este programa:

```bash
cd ~/code/vision
uv run --env-file tracking/.env python test_schema.py
# 3 tablas, todas con descripción
```

## Paso 7: Guardar tu trabajo

```bash
cd ~/code/vision
git add .gitignore pyproject.toml uv.lock tracking test_schema.py
git status --short
```

**Verifica** que `tracking/.env` no aparezca en la lista. Después:

```bash
cd ~/code/vision
git commit -m "feat: add experiment tracking database"
```

## ✅ Resultado

- [ ] La base escucha solo en `127.0.0.1`
- [ ] Vi fallar una clave foránea y un `CHECK`
- [ ] `test_schema.py` encuentra 3 tablas con descripción

## 🧯 Si algo sale mal

| Síntoma | Causa | Solución |
|---|---|---|
| `port is already allocated` | El 5433 está ocupado | Pon 5434 en `compose.yaml` y en `PGPORT` |
| `relation "experiment" already exists` | Ya habías creado las tablas | No hagas nada: siguen ahí |
| `password authentication failed` | Cambiaste `.env` después de crear la base | La clave se fija la primera vez. Si aún no guardaste nada, `docker compose down -v` y repite desde el paso 3 |
| `connection refused` | El contenedor está detenido | `cd ~/code/vision/tracking && docker compose up -d --wait` |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Práctica 02 — Lanzar los experimentos](02-lanzar-los-experimentos.md) | [Práctica 04 — Preguntar con SQL](04-preguntar-con-sql.md) |
