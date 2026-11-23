from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
import joblib
from sklearn.preprocessing import StandardScaler
import random
from collections import Counter
import math
from sklearn.pipeline import Pipeline


def shortest_string_length(strings):
    """
    Find the length of the shortest string in a list.
    :param strings: List of strings
    :return: Length of the shortest string
    """
    return min(len(s) for s in strings)

def calculate_square_count(a, b):
    """
    Calculate the number of squares in a rectangle of size a x b.
    :param a: One dimension of the rectangle
    :param b: The other dimension of the rectangle
    :return: Total number of squares in the rectangle
    """
    # Ensure a is the smaller dimension
    if a > b:
        a, b = b, a
    
    # Calculate the total number of squares using a different formula
    total = 0
    for i in range(1, a + 1):
        total += (a - i + 1) * (b - i + 1)
    return total

import math

def cone_surface_area(radius, height):
    """
    Calculate the surface area of a cone using an alternative approach.
    :param radius: The radius of the cone's base
    :param height: The height of the cone
    :return: The surface area of the cone
    """
    slant_height = math.hypot(radius, height)
    base_area = math.pi * radius ** 2
    lateral_area = math.pi * radius * slant_height
    return base_area + lateral_area

def sum_nested_tuples(tuple1, tuple2):
    """
    Adds corresponding elements of two nested tuples.
    :param tuple1: First nested tuple
    :param tuple2: Second nested tuple
    :return: Resultant nested tuple with summed elements
    """
    result = []
    for i in range(len(tuple1)):
        inner_tuple = []
        for j in range(len(tuple1[i])):
            inner_tuple.append(tuple1[i][j] + tuple2[i][j])
        result.append(tuple(inner_tuple))
    return tuple(result)

def sum_difference(n):
    """
    Calculate the difference between the square of the sum and the sum of the squares
    of the first n natural numbers using mathematical formulas.
    :param n: The number of natural numbers to consider
    :return: The difference between the square of the sum and the sum of the squares
    """
    sum_of_numbers = n * (n + 1) // 2  # Formula for sum of first n natural numbers
    sum_of_squares = n * (n + 1) * (2 * n + 1) // 6  # Formula for sum of squares of first n natural numbers
    square_of_sum = sum_of_numbers ** 2
    return square_of_sum - sum_of_squares

import math

def pentagon_area(side_length):
    """
    Calculate the area of a regular pentagon using trigonometric functions.
    :param side_length: The length of a side of the pentagon
    :return: The area of the pentagon
    """
    # Calculate the central angle of the pentagon
    central_angle = (2 * math.pi) / 5
    # Calculate the apothem using the tangent of half the central angle
    apothem = side_length / (2 * math.tan(central_angle / 2))
    # Calculate the area using the formula: (perimeter * apothem) / 2
    perimeter = 5 * side_length
    area = (perimeter * apothem) / 2
    return area

def organize_nested_lists(nested_list):
    """
    Sorts each sublist within a nested list in ascending order.
    :param nested_list: A list containing sublists to be sorted
    :return: A new list with all sublists sorted
    """
    sorted_list = [sorted(sublist) for sublist in nested_list]
    return sorted_list

def analyze_characters(text):
    """
    Count the number of alphabets, digits, and special characters in a string.
    :param text: The input string to analyze
    :return: A tuple containing counts of alphabets, digits, and special characters
    """
    alpha_count = sum(1 for char in text if char.isalpha())
    digit_count = sum(1 for char in text if char.isdigit())
    special_count = len(text) - alpha_count - digit_count
    return alpha_count, digit_count, special_count

def same_order(list1, list2):
    # Create a dictionary to store the indices of elements in list1
    index_map = {element: idx for idx, element in enumerate(list1)}
    
    # Extract elements from list2 that are also in list1, preserving their order
    filtered_list2 = [element for element in list2 if element in index_map]
    
    # Extract elements from list1 that are also in list2, preserving their order
    filtered_list1 = [element for element in list1 if element in set(list2)]
    
    # Compare the filtered lists to check if their order is the same
    return filtered_list1 == filtered_list2


if __name__ == "__main__":
    pass
