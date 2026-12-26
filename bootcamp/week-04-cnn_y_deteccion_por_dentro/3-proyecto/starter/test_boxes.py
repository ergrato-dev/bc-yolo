"""Pruebas de boxes.py. Si algo falla, Python muestra la línea exacta."""

import math

import numpy as np

from boxes import iou, iou_matrix, nms, nms_by_class

A = (0, 0, 10, 10)

# Los dos casos extremos.
assert iou(A, A) == 1
assert iou(A, (20, 0, 30, 10)) == 0

# El ejemplo de la teoría 04: 50 de intersección y 150 de unión.
assert math.isclose(iou(A, (5, 0, 15, 10)), 50 / 150)

# Una caja dentro de otra: 25 de intersección y 100 de unión.
assert math.isclose(iou(A, (0, 0, 5, 5)), 0.25)

# Separadas en diagonal: las dos restas son negativas y su producto sería positivo.
assert iou(A, (20, 20, 30, 30)) == 0

# Tocarse en un borde no es solaparse, y el orden no importa.
assert iou(A, (10, 0, 20, 10)) == 0
assert iou(A, (5, 5, 20, 20)) == iou((5, 5, 20, 20), A)

# Una caja sin área no provoca una división entre cero.
assert iou((3, 3, 3, 3), (3, 3, 3, 3)) == 0

# La matriz tiene una fila por caja de a y una columna por caja de b.
matrix = iou_matrix([A, (5, 0, 15, 10)], [A, (0, 0, 5, 5), (20, 0, 30, 10)])
assert matrix.shape == (2, 3)
assert np.allclose(matrix[0], [1, 0.25, 0])

# Sin cajas no hay error.
assert iou_matrix([], [A]).shape == (0, 1)
assert nms([], []) == []
assert nms_by_class([], [], []) == []

# TODO 4: escribe cuatro pruebas con cajas pequeñas que puedas calcular a mano.
#   a) iou_matrix da 0 con dos cajas separadas en diagonal.
#   b) nms borra una repetida de menor confianza, aunque aparezca primero en la lista.
#   c) nms conserva dos cajas que se solapan menos que el umbral.
#   d) nms_by_class conserva dos cajas iguales de clases distintas.
raise NotImplementedError("TODO 4")

print("boxes.py: todas las pruebas pasan")
