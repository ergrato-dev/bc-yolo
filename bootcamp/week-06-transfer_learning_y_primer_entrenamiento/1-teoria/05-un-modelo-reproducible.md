# Un modelo reproducible

> Un archivo de pesos sin historia no sirve de mucho: nadie sabe con qué fotos se entrenó ni cómo repetirlo.

**Tiempo estimado**: 15 min

## 🎯 Objetivos

- Enumerar qué hay que anotar para repetir un entrenamiento
- Distinguir un resultado repetible de uno idéntico
- Abrir archivos de pesos sin riesgo

## 1. Qué se anota

| Dato | Si falta... |
|---|---|
| Huella del dataset | No sabes si las fotos cambiaron |
| Huella del modelo de partida | Otro `yolo26n.pt` daría otro resultado |
| Opciones: épocas, tamaño, lote, semilla | No puedes repetirlo |
| Versiones de Ultralytics y PyTorch, y la GPU | No sabes por qué ahora da distinto |
| Huella de los pesos | No sabes si `v1.pt` es el que mediste |

Tu proyecto guarda todo eso en `model_v1.json`. Los pesos no van a git, porque pesan; su registro, sí.

## 2. Repetible no es idéntico

Con la misma semilla, el mismo equipo y las mismas versiones, repetir un entrenamiento en CPU dio exactamente las
mismas notas en las 30 épocas. Entre equipos distintos no ocurre: una GPU suma en otro orden y redondea distinto.

Lo que debes esperar en otro equipo es un resultado **parecido**. Esto también enseña a leer diferencias: si dos
entrenamientos que solo cambian de semilla dan 0,61 y 0,63, una mejora de 0,02 no demuestra nada.

## 3. Un archivo .pt puede ejecutar código

Los pesos de Ultralytics se guardan con **pickle**, un formato de Python que puede llevar instrucciones. Abrir un `.pt` de
un desconocido equivale a ejecutar su programa. En la semana 03 lo evitaste con `weights_only=True`. Los puntos de
control de Ultralytics guardan el modelo completo y necesitan `weights_only=False`, así que la defensa es otra:

- Usa solo pesos que entrenaste tú, o de una fuente oficial.
- Comprueba la huella SHA-256 antes de abrirlos.

## ✅ Comprueba que lo entendiste

- [ ] Digo tres datos sin los que no podría repetir mi entrenamiento
- [ ] Explico por qué una diferencia de 0,02 puede no significar nada
- [ ] No abro archivos `.pt` que me lleguen por un chat

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Colab y los cortes](04-colab-y-los-cortes.md) | [Anexo — Runpod, opcional y de pago](06-anexo-runpod.md) |
