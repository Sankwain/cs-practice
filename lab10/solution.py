import numpy as np


def make_table(rows, columns):
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    table = np.asarray(matrix)
    return table[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    table = np.asarray(matrix, dtype=float).copy()
    table[row_start:row_stop, column_start:column_stop] = value
    return table.tolist()


def matrix_vector_product(matrix, vector):
    return (np.asarray(matrix) @ vector).tolist()
