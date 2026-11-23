from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pandas as pd
import joblib
import random
import os
from sklearn.linear_model import LogisticRegression
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import sys
from sklearn.pipeline import Pipeline


def find_maximum(numbers):
    """
    Find the maximum integer value in a list.
    :param numbers: List of values (mixed types)
    :return: Maximum integer value in the list
    """
    max_num = None
    for item in numbers:
        if isinstance(item, int):
            if max_num is None or item > max_num:
                max_num = item
    return max_num

def check_value(dict_data, target_value):
    """
    Check if all values in the dictionary are equal to the target value.
    :param dict_data: The dictionary to check
    :param target_value: The value to compare against
    :return: True if all values match the target value, False otherwise
    """
    for value in dict_data.values():
        if value != target_value:
            return False
    return True

def get_key_from_index(data, index):
    """
    Retrieve a key from a dictionary based on its index position.
    :param data: The dictionary to access
    :param index: The index of the key to retrieve
    :return: The key at the specified index
    """
    keys = list(data.keys())
    return keys[index]

def is_sum_of_powers_of_two(number):
    """
    Check if a number can be expressed as a sum of powers of two.
    :param number: The number to check
    :return: True if the number is a sum of powers of two, False otherwise
    """
    # A number is a sum of powers of two if it has no odd divisors greater than 1
    # This is equivalent to checking if the number is a power of two or zero
    if number == 0:
        return False
    return (number & (number - 1)) == 0

def kth_element(arr, n, k):
    """
    Find the kth smallest element in an array using a modified selection sort approach.
    :param arr: The input array
    :param n: The size of the array
    :param k: The position of the element to find (1-based index)
    :return: The kth smallest element
    """
    for i in range(k):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr[k - 1]

def combine_dictionaries(dict1, dict2):
    """
    Combines two dictionaries into one.
    :param dict1: The first dictionary
    :param dict2: The second dictionary
    :return: A new dictionary containing all key-value pairs from both dictionaries
    """
    return {**dict1, **dict2}

def remove_spaces(input_string):
    """
    Removes all spaces from the input string using a list comprehension.
    :param input_string: The string to process
    :return: The string without spaces
    """
    return ''.join([char for char in input_string if char != ' '])

import math

def calculate_circle_perimeter(radius):
    """
    Calculate the circumference of a circle using the math module.
    :param radius: The radius of the circle
    :return: The circumference of the circle
    """
    return math.tau * radius

def remove_even_chars(input_str):
    """
    Removes characters at odd indices from the input string.
    :param input_str: The string to process
    :return: A new string with characters at even indices removed
    """
    return ''.join([input_str[i] for i in range(len(input_str)) if i % 2 != 0])

def list_to_number(elements):
    """
    Convert a list of integers into a single integer.
    :param elements: List of integers
    :return: Integer formed by concatenating the list elements
    """
    result = 0
    for num in elements:
        result = result * 10 + num
    return result

def calculate_triangles(N, K):
    """
    Calculate the number of triangles based on given parameters.
    :param N: Total number of points
    :param K: Number of points to form a triangle
    :return: Total number of possible triangles
    """
    if N < K:
        return -1
    
    # Calculate the number of triangles using a different approach
    def combination(n, r):
        if r > n:
            return 0
        return (n * (n - 1)) // 2 if r == 2 else (n * (n - 1) * (n - 2)) // 6
    
    total_triangles = combination(N, 3) - combination(N - K, 3)
    return total_triangles

def count_filtered_names(names):
    """
    Filters names that start with an uppercase letter and the rest are lowercase,
    then returns the total length of the concatenated filtered names.
    :param names: List of names to process
    :return: Total length of the concatenated filtered names
    """
    filtered_names = []
    for name in names:
        if name and name[0].isupper() and name[1:].islower():
            filtered_names.append(name)
    return sum(len(name) for name in filtered_names)

import re

def check_pattern(input_string):
    """
    Check if the input string matches the pattern: one or more uppercase letters followed by one or more lowercase letters.
    :param input_string: The string to check
    :return: 'Yes' if the pattern matches, otherwise 'No'
    """
    # Use a different approach: compile the regex pattern and use fullmatch instead of search
    regex = re.compile(r'^[A-Z]+[a-z]+$')
    if regex.fullmatch(input_string):
        return 'Yes'
    else:
        return 'No'

def find_odd_occurrence(arr):
    """
    Find the element that occurs an odd number of times in the array.
    :param arr: The input array
    :return: The element with an odd occurrence, or -1 if not found
    """
    # Use a dictionary to count occurrences
    occurrence_count = {}
    for num in arr:
        if num in occurrence_count:
            occurrence_count[num] += 1
        else:
            occurrence_count[num] = 1
    
    # Find the element with an odd count
    for num, count in occurrence_count.items():
        if count % 2 != 0:
            return num
    
    return -1

def shell_sort(arr):
    """
    Sort a list using the Shell Sort algorithm with a different approach.
    :param arr: The list to be sorted
    :return: The sorted list
    """
    n = len(arr)
    # Use a different gap sequence (Knuth's sequence)
    gap = 1
    while gap < n // 3:
        gap = 3 * gap + 1

    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        gap //= 3

    return arr

def max_path_sum(triangle, rows, cols):
    # Start from the second last row and move upwards
    for i in range(rows - 2, -1, -1):
        for j in range(len(triangle[i])):
            # Add the maximum of the two adjacent numbers from the row below
            triangle[i][j] += max(triangle[i + 1][j], triangle[i + 1][j + 1])
    # The top element now contains the maximum path sum
    return triangle[0][0]

def find_last_occurrence(s: str, char: str) -> int:
    """
    Find the index of the last occurrence of a character in a string.

    Parameters:
    s (str): The string to search in.
    char (str): The character to find the last occurrence of.

    Returns:
    int: The index of the last occurrence of the character, or -1 if not found.
    """
    # Handle edge case: empty string
    if not s:
        return -1

    # Iterate through the string in reverse to find the last occurrence
    for i in range(len(s) - 1, -1, -1):
        if s[i] == char:
            return i

    # If the character is not found, return -1
    return -1

# Example usage
if __name__ == "__main__":
    test_cases = [
        ("hello world", "o"),  # Normal case
        ("hello world", "z"),  # Character not in string
        ("", "a"),             # Empty string
        ("aaaaa", "a"),        # All characters are the same
        ("hello world", "d"),  # Last character in string
        ("hello world", "h")   # First character in string
    ]

    for s, char in test_cases:
        result = find_last_occurrence(s, char)
        print(f"String: '{s}', Character: '{char}'")
        print(f"Last occurrence index: {result}")
        print("---")

def is_binary_string(s: str) -> bool:
    """
    Check whether the given string is a binary string.

    A binary string consists only of the characters '0' and '1'.

    Parameters:
    s (str): The input string to check.

    Returns:
    bool: True if the string is a binary string, False otherwise.
    """
    # Edge case: If the string is empty, it cannot be a binary string
    if not s:
        return False

    # Iterate through each character in the string
    for char in s:
        # If any character is not '0' or '1', it's not a binary string
        if char not in {'0', '1'}:
            return False

    # If all characters are '0' or '1', it's a binary string
    return True

# Test cases to verify the function
if __name__ == "__main__":
    test_cases = [
        "101010",  # Valid binary string
        "000111",  # Valid binary string
        "102010",  # Invalid binary string (contains '2')
        "abc123",  # Invalid binary string (contains letters and numbers)
        "",        # Empty string (invalid)
        "1",       # Valid binary string (single character)
        "0",       # Valid binary string (single character)
        "1111111", # Valid binary string
        "1010102", # Invalid binary string (contains '2')
    ]

    for test in test_cases:
        result = is_binary_string(test)
        print(f"Input: '{test}'")
        print(f"Is binary string? {result}")
        print("---")

def find_largest_products(list1: list, list2: list, num_products: int) -> list:
    """
    Find the specified number of largest products from two given lists.

    Parameters:
    list1 (list): First list of integers.
    list2 (list): Second list of integers.
    num_products (int): Number of largest products to return.

    Returns:
    list: A list of the largest products in descending order.
    """
    # Edge case: If either list is empty or num_products is invalid, return an empty list
    if not list1 or not list2 or num_products <= 0:
        return []

    # Generate all possible products
    products = [x * y for x in list1 for y in list2]

    # Sort the products in descending order
    sorted_products = sorted(products, reverse=True)

    # Return the top 'num_products' products
    return sorted_products[:num_products]

# Example usage
if __name__ == "__main__":
    # Test cases
    list1 = [1, 2, 3]
    list2 = [4, 5, 6]
    num_products = 3

    result = find_largest_products(list1, list2, num_products)
    print(f"Largest products: {result}")

    # Edge case: Empty list
    print(f"Edge case (empty list): {find_largest_products([], list2, num_products)}")

    # Edge case: Invalid num_products
    print(f"Edge case (invalid num_products): {find_largest_products(list1, list2, 0)}")


if __name__ == "__main__":
    pass
