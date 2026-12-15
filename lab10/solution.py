import numpy as np


def make_table(rows, columns):
    """Таблица формы (rows, columns) из чисел от 0 по порядку."""
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    """Прямоугольный фрагмент матрицы обычным срезом."""
    arr = np.asarray(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    """В независимой копии заменяет прямоугольный срез на value."""
    arr = np.asarray(matrix, dtype=float).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()


def matrix_vector_product(matrix, vector):
    """Произведение матрицы на вектор через @."""
    return (np.asarray(matrix) @ np.asarray(vector)).tolist()


def matrix_multiply(left, right):
    """Матричное произведение left @ right."""
    return (np.asarray(left) @ np.asarray(right)).tolist()


def transpose_matrix(matrix):
    """Транспонированная матрица через .T."""
    return np.asarray(matrix).T.tolist()


def solve_system(matrix, vector):
    """Решение системы matrix @ x = vector через np.linalg.solve."""
    x = np.linalg.solve(np.asarray(matrix, dtype=float), np.asarray(vector, dtype=float))
    return np.round(x, 6).tolist()


def tensor_channel_mean(tensor):
    """Среднее по последней оси тензора."""
    return np.asarray(tensor, dtype=float).mean(axis=-1).tolist()


def point_distance(first, second):
    """Евклидово расстояние между двумя точками."""
    diff = np.asarray(first, dtype=float) - np.asarray(second, dtype=float)
    return round(float(np.linalg.norm(diff)), 6)