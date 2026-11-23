from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
import numpy as np
import math
from sklearn.pipeline import Pipeline


def count_Digit(n):
    return len(str(abs(n)))

def filter_list_by_range(lst, start, end):
    """
    Filters a list of lists, keeping only those where all elements are within the specified range.
    :param lst: List of lists to filter
    :param start: Lower bound of the range
    :param end: Upper bound of the range
    :return: Filtered list of lists
    """
    filtered_list = []
    for sublist in lst:
        if all(start <= element <= end for element in sublist):
            filtered_list.append(sublist)
    return filtered_list

def find_fixed_point(arr, n):
    """
    Find a fixed point in an array using binary search.
    A fixed point is an index i where arr[i] == i.
    :param arr: The input array
    :param n: The size of the array
    :return: The fixed point index or -1 if not found
    """
    left, right = 0, n - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == mid:
            return mid
        elif arr[mid] < mid:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def calculate_series_sum(n):
    """
    Calculate the sum of squares of the first n natural numbers using a loop.
    :param n: The number of terms in the series
    :return: The sum of squares
    """
    sum_squares = 0
    for i in range(1, n + 1):
        sum_squares += i ** 2
    return sum_squares

def is_even(number):
    """
    Check if a number is even using bitwise operation.
    :param number: The number to check
    :return: True if the number is even, False otherwise
    """
    return (number & 1) == 0

def combine_tuples(tuple1, tuple2):
    """
    Combines two tuples by concatenating corresponding elements.
    :param tuple1: The first tuple of strings
    :param tuple2: The second tuple of strings
    :return: A new tuple with concatenated elements
    """
    combined = []
    for i in range(len(tuple1)):
        combined.append(tuple1[i] + tuple2[i])
    return tuple(combined)

def Find_Max_Length(lst):
    """
    Calculate the maximum length of elements in a list.
    :param lst: The list of elements to evaluate
    :return: The maximum length of elements in the list
    """
    maxLength = 0
    for item in lst:
        if len(item) > maxLength:
            maxLength = len(item)
    return maxLength

def is_odd_parity(number):
    """
    Check if the number has odd parity by counting the number of set bits.
    :param number: The integer to check for odd parity
    :return: True if the parity is odd, False otherwise
    """
    # Use the built-in bin function to count the number of '1's in the binary representation
    binary_representation = bin(number)
    count_of_ones = binary_representation.count('1')
    
    # Return True if the count of '1's is odd, otherwise False
    return count_of_ones % 2 == 1

def calculate_dict_depth(d):
    """
    Calculate the depth of a nested dictionary using an iterative approach.
    :param d: The dictionary to calculate depth for
    :return: The depth of the dictionary
    """
    if not isinstance(d, dict):
        return 0
    
    stack = [(d, 1)]
    max_depth = 0
    
    while stack:
        current_dict, current_depth = stack.pop()
        max_depth = max(max_depth, current_depth)
        
        for value in current_dict.values():
            if isinstance(value, dict):
                stack.append((value, current_depth + 1))
    
    return max_depth

from collections import defaultdict

def count_characters(input_string):
    """
    Count the frequency of each character in the input string.
    :param input_string: The string to analyze
    :return: A dictionary with characters as keys and their frequencies as values
    """
    frequency_map = defaultdict(int)
    for char in input_string:
        frequency_map[char] += 1
    return dict(frequency_map)

def contains_none(tuple_data):
    """
    Check if any element in the tuple is None.
    :param tuple_data: The tuple to check for None values
    :return: True if any element is None, otherwise False
    """
    for element in tuple_data:
        if element is None:
            return True
    return False

def check_alternating_pattern(string):
    """
    Check if the characters in the string alternate between two distinct characters.
    :param string: The input string to check
    :return: True if the pattern alternates, False otherwise
    """
    # Check if the first two characters are the same
    if len(string) >= 2 and string[0] == string[1]:
        return False
    
    # Use a set to track unique characters at even and odd positions
    even_chars = set(string[::2])
    odd_chars = set(string[1::2])
    
    # Ensure there is only one unique character in even and odd positions
    if len(even_chars) != 1 or len(odd_chars) != 1:
        return False
    
    # Ensure the characters at even and odd positions are different
    return even_chars.pop() != odd_chars.pop()

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left_child = None
        self.right_child = None

def calculate_tree_depth(root):
    if root is None:
        return 0
    else:
        left_depth = calculate_tree_depth(root.left_child)
        right_depth = calculate_tree_depth(root.right_child)
        return max(left_depth, right_depth) + 1

import math

def generate_hexagon_grid(rows: int, cols: int, hex_size: float) -> list[list[tuple[float, float]]]:
    """
    Generate a grid of hexagon coordinates.

    Parameters:
    rows (int): Number of rows in the grid.
    cols (int): Number of columns in the grid.
    hex_size (float): Size of the hexagon (distance from center to vertex).

    Returns:
    list[list[tuple[float, float]]]: A grid of hexagon coordinates, where each hexagon is represented
    as a list of 6 (x, y) tuples defining its vertices.
    """
    # Validate input parameters
    if rows <= 0 or cols <= 0 or hex_size <= 0:
        raise ValueError("rows, cols, and hex_size must be positive numbers.")

    # Constants for hexagon geometry
    sqrt3 = math.sqrt(3)  # Square root of 3 for hexagon calculations
    hex_width = 2 * hex_size  # Width of a hexagon
    hex_height = sqrt3 * hex_size  # Height of a hexagon

    # Initialize the grid to store hexagon coordinates
    grid = []

    # Generate hexagon coordinates for each row and column
    for row in range(rows):
        row_hexagons = []
        for col in range(cols):
            # Calculate the center of the current hexagon
            center_x = col * hex_width * 0.75
            center_y = row * hex_height

            # Offset every other row to create a staggered grid
            if col % 2 == 1:
                center_y += hex_height / 2

            # Calculate the 6 vertices of the hexagon
            vertices = []
            for i in range(6):
                angle_deg = 60 * i  # Angle in degrees for each vertex
                angle_rad = math.radians(angle_deg)  # Convert to radians
                x = center_x + hex_size * math.cos(angle_rad)
                y = center_y + hex_size * math.sin(angle_rad)
                vertices.append((x, y))

            # Add the hexagon's vertices to the row
            row_hexagons.append(vertices)

        # Add the row of hexagons to the grid
        grid.append(row_hexagons)

    return grid

# Example usage
if __name__ == "__main__":
    # Generate a 3x3 grid of hexagons with size 1.0
    grid = generate_hexagon_grid(rows=3, cols=3, hex_size=1.0)

    # Print the grid of hexagon coordinates
    for row in grid:
        for hexagon in row:
            print(hexagon)
        print("---")


if __name__ == "__main__":
    pass
