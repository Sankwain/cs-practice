import numpy as np


def make_hours():
    return np.arange(0, 22, 3).tolist()


def vector_report(values):
    vector = np.asarray(values, dtype=float)
    return {
        "third": float(vector[2]),
        "last": float(vector[-1]),
        "middle": vector[2:6].tolist(),
        "every_second": vector[::2].tolist(),
        "reversed": vector[::-1].tolist(),
    }


def change_vector(values):
    vector = np.asarray(values, dtype=float).copy()
    vector[2:5] = 99
    vector[::2] = -1
    return vector.tolist()


def cap_above(values, limit):
    vector = np.asarray(values, dtype=float).copy()
    vector[vector > limit] = limit
    return vector.tolist()


def celsius_to_fahrenheit(values):
    celsius = np.asarray(values, dtype=float)
    return (celsius * 9 / 5 + 32).tolist()
