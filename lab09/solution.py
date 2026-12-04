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
