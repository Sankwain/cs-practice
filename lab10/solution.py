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


def matrix_multiply(left, right):
    return (np.asarray(left) @ right).tolist()


def transpose_matrix(matrix):
    return np.asarray(matrix).T.tolist()


def solve_system(matrix, vector):
    solution = np.linalg.solve(matrix, vector)
    return solution.round(6).tolist()


def tensor_channel_mean(tensor):
    return np.asarray(tensor).mean(axis=-1).tolist()


def point_distance(first, second):
    difference = np.asarray(first, dtype=float) - second
    return round(float(np.linalg.norm(difference)), 6)
