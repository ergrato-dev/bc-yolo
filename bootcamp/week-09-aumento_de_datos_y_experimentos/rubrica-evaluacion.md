# Rúbrica de evaluación — Semana 09

> Se aprueba con un **mínimo del 70 % en cada evidencia**, no en el promedio.

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Condición para evaluar:** la entrega incluye `USO-IA.md` completo, según la
> [política de uso de IA](../../docs/uso-de-ia.md). Si falta, se devuelve sin nota y se puede corregir una vez. Ocultar
> el uso de IA se trata como plagio. Declararlo no baja la nota.
<!-- uso-ia:fin -->

## 📊 Distribución

| Evidencia | Peso | Instrumento |
|---|:--:|---|
| 🧠 Conocimiento | 30 % | 8 preguntas |
| 💪 Desempeño | 40 % | Prácticas 01 a 04 |
| 📦 Producto | 30 % | `check_week.py 09` y calidad del informe |

## 🧠 Conocimiento (30 %)

Responde por escrito antes de abrir cada respuesta.

**1.** Tu dominio son señales de tránsito con flechas. ¿Qué aumento apagas y por qué?

<details>
<summary>Respuesta</summary>

`fliplr`. El espejo convierte una flecha a la izquierda en una a la derecha y deja la etiqueta anterior: le enseña un error a la red.

</details>

**2.** Una caja es `(0.2, 0.4, 0.1, 0.3)`. ¿Cuál es después del espejo? ¿Y si la foto queda abajo a la derecha en un mosaico?

<details>
<summary>Respuesta</summary>

Espejo: `(0.8, 0.4, 0.1, 0.3)`. Mosaico: `(0.6, 0.7, 0.05, 0.15)`. Todo se divide entre dos y se suma 0,5 a cada centro.

</details>

**3.** Escribes `lr0=0.02` en una llamada directa a Ultralytics y las notas no cambian nada. ¿Qué pasa?

<details>
<summary>Respuesta</summary>

Con `optimizer=auto`, el valor por defecto, Ultralytics ignora `lr0` y elige el suyo. Hay que indicar también el optimizador.

</details>

**4.** Cambias luz y mosaico a la vez y la nota sube. ¿Qué sabes?

<details>
<summary>Respuesta</summary>

Que la combinación dio mejor nota en esa prueba. No sabes cuál ayudó, ni si uno de los dos perjudica.

</details>

**5.** Con tres semillas, `base` va de 0,60 a 0,66 y una variante de 0,64 a 0,72. ¿Gana, según la regla?

<details>
<summary>Respuesta</summary>

No. Su peor semilla, 0,64, no supera la mejor de `base`, 0,66. Puede ser mejor, pero esta prueba no lo demuestra.

</details>

**6.** ¿Por qué v2 sale de la primera semilla y no de la que sacó mejor nota?

<details>
<summary>Respuesta</summary>

La mejor es, en parte, la más afortunada. Elegirla publica una nota que probablemente no se repita.

</details>

**7.** ¿Por qué la hipótesis no es una columna de `run`?

<details>
<summary>Respuesta</summary>

Se repetiría en cada semilla. Al corregir una y olvidar otra, habría dos versiones. Va una sola vez, en `experiment`.

</details>

**8.** ¿Qué impide `UNIQUE (experiment_id, seed)`?

<details>
<summary>Respuesta</summary>

Registrar dos veces la misma semilla de un experimento, que le daría más peso en la media.

</details>

## 💪 Desempeño (40 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Aumentos (10) | Calcula una caja a mano y justifica qué admite su dominio | Ejecuta el programa y reconoce cada aumento | Las cajas no siguen a los objetos |
| Plan (10) | Hipótesis que salen de errores propios, en git antes de entrenar | Plan válido, con hipótesis copiadas de la prueba | Cambia varias opciones a la vez |
| Base de datos (10) | Explica cada tabla y provoca dos errores de restricción | La levanta y crea las tablas | Está abierta a la red, o subió la clave |
| SQL (10) | Escribe una consulta propia con `JOIN` y `GROUP BY` | Lee las de la práctica y las modifica | No sabe de qué tabla sale cada columna |

## 📦 Producto (30 %)

| Criterio | Excelente (100 %) | Suficiente (70 %) | Insuficiente |
|---|---|---|---|
| Comprobación (15) | 14 de 14 | De 10 a 13 | Menos de 10 |
| Informe (10) | Explica qué condición cumplió cada variante y compara fotos concretas | Presenta la tabla y la decisión | Sin decisión, o con datos inventados |
| Honestidad (5) | Cuenta lo que salió mal y no afirma de más. "Nadie ganó" vale lo mismo que un ganador | — | Cambió la regla o el plan después de ver las notas |

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Proyecto — Un modelo v2 con pruebas](3-proyecto/README.md) | [eBooks gratuitos — Semana 09](4-recursos/ebooks-free/README.md) |
