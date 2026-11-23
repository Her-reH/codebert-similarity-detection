import os
from sklearn.linear_model import LogisticRegression
import json
import joblib
import random
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import math
from collections import Counter
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt


import re

def verify_patterns_in_text(text, patterns):
    """
    Check if any of the given patterns are found in the text.
    :param text: The text to search within
    :param patterns: A list of patterns to search for
    :return: 'Matched!' if any pattern is found, otherwise 'Not Matched!'
    """
    matched = any(re.search(pattern, text) for pattern in patterns)
    return 'Matched!' if matched else 'Not Matched!'

def find_missing_smallest(arr, start, end):
    while start <= end:
        mid = (start + end) // 2
        if arr[mid] == mid:
            start = mid + 1
        else:
            end = mid - 1
    return start

def difference_even_odd(lst):
    """
    Calculate the difference between the first even and first odd number in a list.
    :param lst: The list of numbers to process
    :return: The difference between the first even and first odd number
    """
    even_num = -1
    odd_num = -1
    
    for num in lst:
        if even_num == -1 and num % 2 == 0:
            even_num = num
        if odd_num == -1 and num % 2 != 0:
            odd_num = num
        if even_num != -1 and odd_num != -1:
            break
    
    return even_num - odd_num

def subtract_tuples(tuple1, tuple2):
    """
    Subtracts corresponding elements of two tuples.
    :param tuple1: The first tuple
    :param tuple2: The second tuple
    :return: A tuple with the result of element-wise subtraction
    """
    result = []
    for idx in range(len(tuple1)):
        result.append(tuple1[idx] - tuple2[idx])
    return tuple(result)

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
    return snake_case.lstrip("_")

def locate_element(array, intervals, rotations, position):
    # Reverse the rotations to process them in the correct order
    for rotation in reversed(range(rotations)):
        start, end = intervals[rotation]
        # Check if the position is within the current range
        if start <= position <= end:
            # Adjust the position based on the rotation
            if position == start:
                position = end
            else:
                position -= 1
    # Return the element at the final position
    return array[position]

def re_order(arr):
    """
    Reorder the array by moving all non-zero elements to the front and filling the rest with zeros.
    :param arr: The input array
    :return: The reordered array
    """
    # Use list comprehension to filter non-zero elements
    non_zeros = [x for x in arr if x != 0]
    # Append zeros to match the original array length
    reordered = non_zeros + [0] * (len(arr) - len(non_zeros))
    return reordered

def find_equilibrium(arr):
    """
    Find the equilibrium index in an array where the sum of elements before the index
    equals the sum of elements after the index.
    :param arr: The input array
    :return: The equilibrium index or -1 if no such index exists
    """
    # Calculate the total sum of the array
    total = sum(arr)
    # Initialize a variable to track the cumulative sum from the left
    cumulative = 0
    # Iterate through the array to find the equilibrium index
    for index in range(len(arr)):
        # Subtract the current element from the total sum to get the right sum
        total -= arr[index]
        # Check if the cumulative sum equals the remaining sum
        if cumulative == total:
            return index
        # Add the current element to the cumulative sum
        cumulative += arr[index]
    # Return -1 if no equilibrium index is found
    return -1

import cmath

def convert_to_polar_and_rectangular(a, b):
    # Create a complex number from the given coordinates
    z = complex(a, b)
    
    # Convert the complex number to polar coordinates
    polar_form = cmath.polar(z)
    
    # Convert polar coordinates (magnitude 2, angle pi) back to rectangular form
    rectangular_form = cmath.rect(2, cmath.pi)
    
    # Return both polar and rectangular forms
    return polar_form, rectangular_form

def extract_first_last_elements(tuple_data):
    """
    Extracts the first and last elements from a tuple.
    :param tuple_data: The input tuple
    :return: A tuple containing the first and last elements
    """
    first_element = next(iter(tuple_data), None)
    last_element = next(reversed(tuple_data), None)
    return (first_element, last_element)

def extract_column(matrix, col_index):
    """
    Extracts the specified column from a 2D list (matrix).
    :param matrix: The 2D list (matrix) to extract from
    :param col_index: The index of the column to extract
    :return: A list containing the elements of the specified column
    """
    column_elements = []
    for row in matrix:
        if col_index < len(row):
            column_elements.append(row[col_index])
    return column_elements

def calculate_unique_product(elements):
    """
    Calculate the product of unique elements in a list.
    :param elements: List of integers
    :return: Product of unique elements
    """
    unique_elements = list(set(elements))  # Remove duplicates
    product = 1
    for num in unique_elements:
        product *= num
    return product

def filter_non_empty(elements):
    """
    Filters out empty elements from a list.
    :param elements: The list to filter
    :return: A new list without empty elements
    """
    filtered_list = []
    for item in elements:
        if item:  # Check if the item is non-empty
            filtered_list.append(item)
    return filtered_list

import re

def substitute_special_chars(input_text, max_replacements):
    """
    Substitute special characters (spaces, commas, periods) with colons in the input text.
    :param input_text: The text to process
    :param max_replacements: Maximum number of substitutions to perform
    :return: The modified text with substitutions
    """
    pattern = r"[ ,.]"
    replacement = ":"
    return re.sub(pattern, replacement, input_text, count=max_replacements)

def filter_non_empty_tuples(input_list):
    """
    Filters out tuples that contain only None values from a list of tuples.
    :param input_list: List of tuples to filter
    :return: String representation of the filtered list
    """
    filtered_list = []
    for item in input_list:
        if any(element is not None for element in item):
            filtered_list.append(item)
    return str(filtered_list)

def count_elements_in_range(lst, lower_bound, upper_bound):
    """
    Count the number of elements in a list that fall within a specified range.
    :param lst: The list of elements to check
    :param lower_bound: The minimum value of the range
    :param upper_bound: The maximum value of the range
    :return: The count of elements within the range
    """
    return sum(1 for x in lst if lower_bound <= x <= upper_bound)

def sort_by_occurrence(items):
    """
    Groups items by their first element, removes duplicates in the second element,
    and counts the occurrences of the second element.
    :param items: List of tuples to process
    :return: List of tuples with grouped, deduplicated, and counted results
    """
    from collections import defaultdict

    # Group items by the first element
    grouped = defaultdict(list)
    for key, value in items:
        grouped[key].append(value)

    # Process each group to remove duplicates and count occurrences
    result = []
    for key, values in grouped.items():
        unique_values = list(set(values))  # Remove duplicates
        count = len(values)  # Count occurrences
        result.append((key, *unique_values, count))

    return result


if __name__ == "__main__":
    pass
