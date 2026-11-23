import sys
import os
import json
from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt
import joblib
import numpy as np
import math
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from collections import Counter
import random


def is_min_heap(arr, index):
    # Base case: If the current node is a leaf, it's a valid min-heap
    if 2 * index + 1 >= len(arr):
        return True
    
    # Check the left child
    is_left_valid = arr[index] <= arr[2 * index + 1] and is_min_heap(arr, 2 * index + 1)
    
    # Check the right child if it exists
    if 2 * index + 2 < len(arr):
        is_right_valid = arr[index] <= arr[2 * index + 2] and is_min_heap(arr, 2 * index + 2)
    else:
        is_right_valid = True  # No right child, so it's valid
    
    # Return True only if both left and right subtrees are valid
    return is_left_valid and is_right_valid

def gcd_recursive(x, y):
    if x > y:
        larger, smaller = x, y
    else:
        larger, smaller = y, x
    
    if smaller == 0:
        return larger
    elif smaller == 1:
        return 1
    else:
        return gcd_recursive(smaller, larger % smaller)

def toggle_even_bits(n):
    result = 0
    position = 0
    num = n
    while num > 0:
        if position % 2 != 0:
            result |= (1 << position)
        position += 1
        num >>= 1
    return n ^ result

def Find_Max(lst):
    max_val = lst[0]
    for num in lst:
        if num > max_val:
            max_val = num
    return max_val

def cube_surface_area(side_length):
    return sum([side_length ** 2] * 6)

def sorted_models(models):
    def get_color(model):
        return model['color']
    
    sorted_models = []
    for model in sorted(models, key=get_color):
        sorted_models.append(model)
    return sorted_models

import re

def validate_email(email):
    pattern = '^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$'
    if not re.match(pattern, email):
        return "Invalid Email"
    return "Valid Email"

def invert_elements(input_tuple):
    inverted = []
    for element in input_tuple:
        inverted.append(~element)
    return tuple(inverted)

def even_position(nums):
    for i in range(len(nums)):
        if nums[i] % 2 != i % 2:
            return False
    return True

def add_dict_to_tuple(test_tup, test_dict):
    # Convert the tuple to a list, add the dictionary, and convert back to a tuple
    return tuple([*test_tup, test_dict])

def intersection_array(array_nums1, array_nums2):
    result = [x for x in array_nums2 if x in array_nums1]
    return result

def find_Most_Significant_Bit(num):
    if num == 0:
        return 0
    msb = 0
    while num > 1:
        num = num // 2
        msb += 1
    return 1 << msb

def create_3d_array(x, y, z):
    result = []
    for i in range(z):
        layer = []
        for j in range(y):
            row = ['*'] * x
            layer.append(row)
        result.append(layer)
    return result

def determine_triangle_type(side1, side2, side3):
    side1_sq = side1 ** 2
    side2_sq = side2 ** 2
    side3_sq = side3 ** 2

    if (side1_sq + side2_sq == side3_sq or 
        side1_sq + side3_sq == side2_sq or 
        side2_sq + side3_sq == side1_sq):
        return "Right-angled Triangle"
    elif (side1_sq > side2_sq + side3_sq or 
          side2_sq > side1_sq + side3_sq or 
          side3_sq > side1_sq + side2_sq):
        return "Obtuse-angled Triangle"
    else:
        return "Acute-angled Triangle"

def capitalize_first_last_letters(input_str):
    words = input_str.title().split()
    modified_words = []
    for word in words:
        if len(word) > 1:
            modified_word = word[:-1] + word[-1].upper()
        else:
            modified_word = word.upper()
        modified_words.append(modified_word)
    return " ".join(modified_words)

def get_max_value(input_list):
    max_val = float('-inf')
    for sublist in input_list:
        for item in sublist:
            if int(item) > max_val:
                max_val = int(item)
    return max_val

def replace_last_element_with_list(main_list: list, replacement_list: list) -> list:
    """
    Replace the last element of the main list with the replacement list.

    Parameters:
    main_list (list): The original list whose last element will be replaced.
    replacement_list (list): The list to replace the last element of the main list.

    Returns:
    list: The modified list with the last element replaced by the replacement list.
    """
    # Handle edge case: if the main list is empty, return the replacement list
    if not main_list:
        return replacement_list

    # Replace the last element of the main list with the replacement list
    main_list[-1] = replacement_list

    return main_list


# Example usage and testing
if __name__ == "__main__":
    # Test case 1: Normal case
    main_list = [1, 2, 3, 4]
    replacement_list = [5, 6]
    result = replace_last_element_with_list(main_list, replacement_list)
    print(f"Test case 1: {result}")  # Expected output: [1, 2, 3, [5, 6]]

    # Test case 2: Empty main list
    main_list = []
    replacement_list = [7, 8]
    result = replace_last_element_with_list(main_list, replacement_list)
    print(f"Test case 2: {result}")  # Expected output: [7, 8]

    # Test case 3: Single-element main list
    main_list = [9]
    replacement_list = [10, 11]
    result = replace_last_element_with_list(main_list, replacement_list)
    print(f"Test case 3: {result}")  # Expected output: [[10, 11]]

    # Test case 4: Empty replacement list
    main_list = [12, 13, 14]
    replacement_list = []
    result = replace_last_element_with_list(main_list, replacement_list)
    print(f"Test case 4: {result}")  # Expected output: [12, 13, []]

def concatenate_tuple_elements(tuple_data: tuple, delimiter: str) -> str:
    """
    Concatenates each element of a tuple into a single string, separated by a delimiter.

    Parameters:
    tuple_data (tuple): The tuple containing elements to concatenate.
    delimiter (str): The string used to separate the elements.

    Returns:
    str: A single string with all elements concatenated by the delimiter.
    """
    # Handle edge case: empty tuple
    if not tuple_data:
        return ""

    # Convert each element to a string and join them with the delimiter
    return delimiter.join(str(element) for element in tuple_data)


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ((1, 2, 3), "-"),       # Normal case with integers
        (("a", "b", "c"), " "), # Normal case with strings
        ((), ","),              # Empty tuple
        ((True, False), "|"),   # Tuple with boolean values
        ((3.14, "pi"), " -> ")  # Tuple with mixed data types
    ]

    for tuple_data, delimiter in test_cases:
        result = concatenate_tuple_elements(tuple_data, delimiter)
        print(f"Tuple: {tuple_data}, Delimiter: '{delimiter}'")
        print(f"Result: '{result}'")
        print("---")


if __name__ == "__main__":
    pass
