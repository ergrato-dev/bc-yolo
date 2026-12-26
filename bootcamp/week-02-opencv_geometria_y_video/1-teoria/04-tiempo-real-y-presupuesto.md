# Tiempo real y presupuesto por fotograma

> "Va rápido" no es una medida. A 30 fps tienes 33 milisegundos por fotograma, y todo lo que haces
> tiene que caber ahí.

**Tiempo estimado**: 35 min

## 🎯 Objetivos

- Calcular el tiempo disponible por fotograma
- Medir el tiempo del modelo sin engañarte
- Elegir cada cuántos fotogramas detectar

## 1. El presupuesto

```text
presupuesto = 1000 ms / fps
30 fps -> 33,3 ms
15 fps -> 66,7 ms
```

En ese tiempo hay que leer, detectar, dibujar y escribir. Si no alcanza:

- **Con un archivo** no pasa nada grave: el proceso tarda más que el video.
- **Con una cámara** los fotogramas se acumulan y lo que ves es cada vez más viejo.

**Tiempo real** significa procesar al ritmo en que llegan los datos.

## 2. Latencia y throughput

| Término | Pregunta | Unidad |
|---|---|---|
| **Latencia** (*latency*) | ¿Cuánto tarda un fotograma? | ms |
| **Rendimiento** (*throughput*) | ¿Cuántos fotogramas por segundo proceso? | fps |

Procesar en lotes sube el *throughput*, pero empeora la latencia: el primer fotograma espera a que se
complete el lote. Para contar carros en una grabación importa el *throughput*. Para frenar una máquina
importa la latencia.

## 3. Medir bien

1. **Descarta el primer fotograma.** Incluye la preparación del modelo.
2. **Usa la mediana, no el promedio.** La **mediana** es el valor del centro al ordenar todos los
   tiempos. Una pausa puntual del sistema dispara el promedio y casi no mueve la mediana.
3. **Mide en el equipo donde va a correr.** El tiempo de otro computador no te sirve.
4. **Mide varias veces.** En el mismo equipo, dos ejecuciones de la práctica 04 dieron 38,6 y 32,5 ms.

Con esos números, el mismo equipo no alcanza 30 fps en una ejecución y lo logra en la otra. Un sistema
tan justo no es confiable: deja margen.

## 4. Detectar cada N fotogramas

![Presupuesto por fotograma y detección cada tres fotogramas](../0-assets/03-presupuesto-de-video.svg)

En 33 ms casi nada cambia de lugar. Puedes detectar uno de cada tres fotogramas y mantener dibujadas
las últimas cajas. El presupuesto pasa de 33 a 100 ms por detección.

El costo es que la caja queda **atrasada**. Cuánto depende de la velocidad del objeto:

```text
atraso máximo = velocidad en píxeles por fotograma x (N - 1)
10 píxeles por fotograma, N = 3 -> hasta 20 píxeles
```

20 píxeles no importan en un objeto de 400, pero dejan por fuera a uno de 25. Con objetos lentos y
grandes puedes subir N. Con rápidos y pequeños, no. En la semana 12, el *tracking* corrige parte de ese
atraso.

## 5. Otras formas de ganar tiempo

| Opción | Costo |
|---|---|
| Reducir la entrada del modelo, por ejemplo de 640 a 480 | Pierde objetos pequeños |
| Usar una GPU | Dinero o disponibilidad |
| Exportar el modelo a otro formato (semana 13) | Trabajo adicional y posible pérdida de precisión |

## 🧯 Errores comunes

| Error | Consecuencia | Qué hacer |
|---|---|---|
| Medir solo `model.predict` | Olvidas la lectura, el dibujo y la escritura | Mide también el ciclo completo |
| Publicar los fps de una sola ejecución | Prometes algo que no se sostiene | Repite y reporta la mediana |
| Elegir N mirando solo el tiempo | Cajas atrasadas sobre objetos rápidos | Mira el video resultante |

## ✅ Comprueba que lo entendiste

- [ ] Calculo el presupuesto a 25 fps (respuesta: 40 ms)
- [ ] Explico por qué se usa la mediana
- [ ] Sé qué dos características del objeto deciden N

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Qué es un video](03-que-es-un-video.md) | [Práctica 01 — Letterbox](../2-practicas/01-letterbox.md) |
