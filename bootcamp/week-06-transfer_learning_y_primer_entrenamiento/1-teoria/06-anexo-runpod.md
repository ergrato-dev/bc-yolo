# Anexo — Runpod, opcional y de pago

> Alquilar una GPU por segundos es una salida cuando Colab no te da ninguna. Ninguna entrega lo exige.

**Tiempo estimado**: 10 min, fuera de las 10 horas

## 1. Qué cambia frente a Colab

| | Colab gratuito | Runpod |
|---|---|---|
| Costo | Ninguno | Se cobra por segundo, y también el disco |
| GPU | La que haya, o ninguna | La que eliges, si hay disponible |
| Cortes | Frecuentes | La máquina sigue encendida hasta que la detienes |
| Riesgo | Perder la sesión | **Olvidarla encendida y pagar** |

Runpod llama **Pod** a la máquina que alquilas. El precio está en la pantalla donde la creas y en
[su página de precios](https://www.runpod.io/pricing): míralo ahí, porque cambia.

## 2. Qué disco conserva los datos

- **Container disk**: se borra al detener el Pod.
- **Volume disk**, en `/workspace`: sobrevive al detenerlo y **se borra al eliminarlo**. Detenido, se sigue cobrando, y al
  doble por GB que encendido.
- **Network volume**: existe aparte y se cobra hasta que lo elimines.

Tu proyecto va completo en `/workspace`.

## 3. Cómo se usa tu proyecto

1. Crea un Pod desde una plantilla oficial de PyTorch, con JupyterLab activado y 20 GB o más de disco en `/workspace`.
2. Abre JupyterLab, sube `vision-v1.zip` a `/workspace` y abre una terminal.
3. Prepara y entrena con los mismos comandos del cuaderno de Colab, cambiando las rutas:

```bash
mkdir -p /workspace/vision && cd /workspace/vision
python3 -m zipfile -e /workspace/vision-v1.zip .
mkdir -p models
curl -fsSL https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26n.pt -o models/yolo26n.pt
echo "9b09cc8bf347f0fc8a5f7657480587f25db09b34bf33b0652110fb03a8ad4fef  models/yolo26n.pt" | sha256sum --check
curl -LsSf https://astral.sh/uv/0.13.17/install.sh -o /workspace/uv-install.sh
UV_INSTALL_DIR=/workspace/bin UV_NO_MODIFY_PATH=1 sh /workspace/uv-install.sh
/workspace/bin/uv sync --project colab --locked
/workspace/bin/uv run --project colab python train.py --name v1 --data v1
```

4. Descarga la carpeta `runs/v1` y **elimina el Pod** (*Terminate*). Comprueba en la consola que no queda ninguno, ni
   volúmenes.

> Estos pasos se escribieron con la documentación de Runpod del 2026-12-26 y no se probaron en un Pod real.

## 4. Antes de pagar

- Prueba primero en tu equipo con `try_train.py check`: un error de rutas cuesta lo mismo por segundo que un
  entrenamiento.
- Carga el saldo mínimo y no actives la recarga automática.
- Tus fotos quedan en un servidor de otra empresa: vale lo que decidiste sobre privacidad.

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Un modelo reproducible](05-un-modelo-reproducible.md) | [Práctica 01 — Ensayar antes de entrenar](../2-practicas/01-ensayar-antes-de-entrenar.md) |
