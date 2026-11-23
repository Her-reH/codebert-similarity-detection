from functools import reduce
from operator import mul

def calculate_product(values):
    """
    Calculate the product of all elements in a list using reduce and mul.
    :param values: List of numbers
    :return: Product of all elements
    """
    return reduce(mul, values, 1)

def find_kth_column_product(matrix, k):
    """
    Find the product of elements in the k-th column of a matrix.
    :param matrix: 2D list (matrix)
    :param k: Column index
    :return: Product of elements in the k-th column
    """
    column_elements = [row[k] for row in matrix]
    return calculate_product(column_elements)
