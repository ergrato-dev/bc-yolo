# 📖 Glosario — Semana 08

**Ablación** (*ablation*): quitar una pieza y medir cuánto se pierde.

**Asignación** (*label assignment*): decidir, al entrenar, qué casillas responden por cada objeto.

**Atención** (*attention*): operación en la que cada casilla se compara con todas las demás.

**Backbone**: parte de la red que reduce la foto y aprende qué hay en ella.

**BCE** (*binary cross-entropy*): pérdida de una pregunta de sí o no.

**Cabeza** (*head*): parte final, que da la clase y la caja de cada casilla.

**Casilla positiva**: la que responde por un objeto durante el entrenamiento.

**CIoU**: IoU que además tiene en cuenta la distancia entre centros y la proporción.

**Concat**: poner los canales de un mapa detrás de los de otro.

**Conexión residual**: suma de la entrada de un bloque a su salida.

**Cuello** (*neck*): parte que combina mapas de distinto tamaño.

**FPN y PAN**: recorridos del cuello, del mapa pequeño al grande y de vuelta.

**Fusionar** (*fuse*): meter la normalización dentro de la convolución para ir más rápido.

**Hook**: función que PyTorch llama cuando una capa termina.

**Latencia**: tiempo que tarda una imagen en procesarse.

**Mediana**: valor que queda en la mitad al ordenar las medidas.

**Normalización por lotes** (*batch normalization*): ajuste que deja los valores de cada canal en un tamaño parecido.

**p95**: valor que no superan el 95 % de las medidas.

**Sigmoide**: función que convierte cualquier número en uno entre 0 y 1.

**SiLU**: activación parecida a ReLU, con una curva suave.

**TAL** (*task-aligned learning*): asignación que premia a las casillas que aciertan clase y caja.

**Upsample**: agrandar un mapa repitiendo o interpolando sus valores.

---

| ← Anterior | Siguiente → |
|:---|---:|
| [Webgrafía — Semana 08](../4-recursos/webgrafia/README.md) | [Semana 09 — Aumento de datos, hiperparámetros y experimentos](../../week-09-aumento_de_datos_y_experimentos/README.md) |
