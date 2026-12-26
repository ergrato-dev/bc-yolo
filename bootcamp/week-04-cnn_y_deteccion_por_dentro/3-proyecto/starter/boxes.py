"""Medidas entre cajas x1, y1, x2, y2 y eliminación de repetidas (NMS).

Las cajas van en un arreglo (N, 4) y las confianzas en otro de N números.
Los demás programas importan este módulo.
"""

import numpy as np


def iou(a, b):
    """Devuelve la intersección dividida entre la unión de dos cajas, de 0 a 1."""
    width = min(a[2], b[2]) - max(a[0], b[0])
    height = min(a[3], b[3]) - max(a[1], b[1])
    # Si las cajas no se tocan, la resta da negativo: no hay intersección.
    intersection = max(width, 0) * max(height, 0)
    area_a = (a[2] - a[0]) * (a[3] - a[1])
    area_b = (b[2] - b[0]) * (b[3] - b[1])
    union = area_a + area_b - intersection
    return intersection / union if union > 0 else 0.0


def iou_matrix(a, b):
    """IoU de cada caja de a con cada caja de b. Devuelve un arreglo (len(a), len(b))."""
    a = np.asarray(a, dtype=float).reshape(-1, 4)
    b = np.asarray(b, dtype=float).reshape(-1, 4)
    # TODO 1: la misma cuenta de iou, sin bucles. a[:, None, 2] tiene forma (N, 1) y
    # b[None, :, 2] tiene forma (1, M): np.minimum las combina en (N, M).
    # Donde la unión sea 0, el resultado es 0.
    raise NotImplementedError("TODO 1")


def nms(boxes, scores, threshold=0.5):
    """Devuelve las posiciones de las cajas que quedan, de mayor a menor confianza."""
    boxes = np.asarray(boxes, dtype=float).reshape(-1, 4)
    order = np.argsort(-np.asarray(scores, dtype=float), kind="stable")
    # TODO 2: mientras queden posiciones en order, guarda la primera en keep y deja en
    # order solo las que tengan con ella un IoU menor o igual que threshold.
    raise NotImplementedError("TODO 2")


def nms_by_class(boxes, scores, classes, threshold=0.5):
    """Aplica nms a cada clase por separado. El resultado va de mayor a menor confianza."""
    boxes = np.asarray(boxes, dtype=float).reshape(-1, 4)
    scores, classes = np.asarray(scores, dtype=float), np.asarray(classes)
    # TODO 3: para cada clase, busca sus posiciones con np.flatnonzero, llama a nms con
    # ellas y traduce el resultado a posiciones del arreglo completo. Ordena al final.
    raise NotImplementedError("TODO 3")
