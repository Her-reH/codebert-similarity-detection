from sklearn.neighbors import KNeighborsClassifier
import numpy as np
from pathlib import Path
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import random
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import math
import sys
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def verify_tuple_elements(test_tuple, K):
    """
    Check if all elements in the test_tuple are present in the set K.
    :param test_tuple: The tuple to verify
    :param K: The set to check against
    :return: True if all elements are in K, False otherwise
    """
    for element in test_tuple:
        if element not in K:
            return False
    return True

import math

def magnitude_of_complex(real_part, imaginary_part):
    """
    Calculate the magnitude of a complex number using the Pythagorean theorem.
    :param real_part: The real component of the complex number
    :param imaginary_part: The imaginary component of the complex number
    :return: The magnitude of the complex number
    """
    return math.sqrt(real_part**2 + imaginary_part**2)

def calculate_unique_sum(elements, size):
    """
    Calculate the sum of unique elements in a list.
    :param elements: The list of elements
    :param size: The size of the list
    :return: The sum of unique elements
    """
    unique_elements = set(elements)  # Use a set to automatically filter duplicates
    return sum(unique_elements)  # Sum the unique elements

def maximum_absolute_difference(array, size):
    """
    Calculate the maximum absolute difference in the array.
    :param array: The input array of numbers
    :param size: The size of the array
    :return: The maximum absolute difference
    """
    sorted_array = sorted(array)
    return sorted_array[-1] - sorted_array[0]

def check_decimal(value):
    """
    Check if the input is a valid decimal number with up to two decimal places.
    :param value: The input string to check
    :return: True if valid, False otherwise
    """
    try:
        # Split the input into integer and fractional parts
        parts = value.split('.')
        # Check if there are more than two parts (invalid)
        if len(parts) > 2:
            return False
        # Check if the integer part is valid
        if not parts[0].isdigit():
            return False
        # Check if the fractional part is valid (if it exists)
        if len(parts) == 2:
            if not parts[1].isdigit() or len(parts[1]) > 2:
                return False
        return True
    except AttributeError:
        # Handle non-string inputs
        return False

def unique_Characters(s):
    """
    Check if all characters in the string are unique using a set.
    :param s: The string to check for uniqueness
    :return: True if all characters are unique, False otherwise
    """
    return len(set(s)) == len(s)

def calculate_square_count(a, b):
    """
    Calculate the total number of squares in a rectangle of size a x b.
    :param a: One dimension of the rectangle
    :param b: The other dimension of the rectangle
    :return: Total number of squares
    """
    # Ensure a is the smaller dimension
    if a > b:
        a, b = b, a
    
    # Calculate the sum of squares using a different mathematical approach
    total = 0
    for i in range(1, a + 1):
        total += (a - i + 1) * (b - i + 1)
    
    return total

from collections import defaultdict

def count_occurrences(tuple_data, list_data):
    """
    Count the number of occurrences of tuple elements in the list.
    :param tuple_data: The tuple to check for occurrences
    :param list_data: The list to search for occurrences
    :return: The count of occurrences
    """
    # Create a frequency map for the list
    freq_map = defaultdict(int)
    for element in list_data:
        freq_map[element] += 1
    
    # Calculate the total occurrences of tuple elements in the list
    total = 0
    for item in tuple_data:
        total += freq_map.get(item, 0)
    
    return total


if __name__ == "__main__":
    pass
