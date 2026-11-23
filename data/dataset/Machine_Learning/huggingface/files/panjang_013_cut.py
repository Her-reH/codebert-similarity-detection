from sklearn.neighbors import KNeighborsClassifier
import json
from collections import Counter
import math
import random
import sys
import matplotlib.pyplot as plt
import joblib


def remove_none_values(input_dict):
    """
    Remove key-value pairs from the dictionary where the value is None.
    :param input_dict: The dictionary to process
    :return: A new dictionary without None values
    """
    cleaned_dict = {}
    for key, value in input_dict.items():
        if value is not None:
            cleaned_dict[key] = value
    return cleaned_dict

def calculate_divisor(a, b):
    """
    Determines the divisor based on the given values.
    :param a: First integer
    :param b: Second integer
    :return: The divisor value
    """
    # Use a ternary operator to simplify the logic
    return b if a == b else 2

def convert_camel_to_snake(input_str):
    """
    Convert a camelCase string to snake_case.
    :param input_str: The camelCase string to convert
    :return: The snake_case version of the input string
    """
    snake_case = ""
    for char in input_str:
        if char.isupper():
            snake_case += "_" + char.lower()
        else:
            snake_case += char
    return snake_case.lstrip('_')

import math

def calculate_min_operations(x, y):
    """
    Calculate the minimum operations required to make x and y equal.
    :param x: First integer
    :param y: Second integer
    :return: Number of operations
    """
    if x > y:
        x, y = y, x  # Swap values if x is greater than y
    gcd_value = math.gcd(x, y)
    y_normalized = y // gcd_value
    return y_normalized - 1

def minimum_path_sum(matrix):
    """
    Calculate the minimum sum path from the top to the bottom of the triangle.
    :param matrix: A 2D list representing the triangle.
    :return: The minimum sum path.
    """
    # Start from the second last row and move upwards
    for row in range(len(matrix) - 2, -1, -1):
        for col in range(len(matrix[row])):
            # Update the current cell with the minimum of the two adjacent cells below it
            matrix[row][col] += min(matrix[row + 1][col], matrix[row + 1][col + 1])
    
    # The top cell now contains the minimum sum path
    return matrix[0][0]

import math

def get_Min_Squares(n):
    dp = [float('inf')] * (n + 1)
    dp[0] = 0
    for i in range(1, n + 1):
        j = 1
        while j * j <= i:
            dp[i] = min(dp[i], dp[i - j * j] + 1)
            j += 1
    return dp[n]

import math

def calculate_sphere_surface(radius):
    """
    Calculate the surface area of a sphere using a different approach.
    :param radius: The radius of the sphere
    :return: The surface area of the sphere
    """
    return 2 * math.pi * radius * (2 * radius)


if __name__ == "__main__":
    pass
