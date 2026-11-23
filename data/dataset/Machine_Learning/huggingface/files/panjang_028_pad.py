from collections import Counter
import pandas as pd
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import math
import random
from sklearn.ensemble import RandomForestClassifier
import json
import matplotlib.pyplot as plt
import os
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


import re

def find_patterns(input_text, regex_list):
    for regex in regex_list:
        if re.search(regex, input_text):
            return 'Matched!'
        else:
            return 'Not Matched!'

def find_min_missing(arr, start, end):
    if start > end:
        return start
    middle = start + (end - start) // 2
    if arr[middle] == middle:
        return find_min_missing(arr, middle + 1, end)
    else:
        return find_min_missing(arr, start, middle - 1)

def difference_even_odd(numbers):
    initial_even = next((num for num in numbers if num % 2 == 0), -1)
    initial_odd = next((num for num in numbers if num % 2 != 0), -1)
    return initial_even - initial_odd

def subtract_tuples(tuple1, tuple2):
    result = tuple(map(lambda x, y: x - y, tuple1, tuple2))
    return result

import re

def convert_camel_to_snake(input_string):
    temp_str = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', input_string)
    return re.sub('([a-z0-9])([A-Z])', r'\1_\2', temp_str).lower()

def locate_Element(array, intervals, rotations_count, position):
    for j in range(rotations_count - 1, -1, -1):
        start = intervals[j][0]
        end = intervals[j][1]
        if (start <= position and end >= position):
            if (position == start):
                position = end
            else:
                position = position - 1
    return array[position]

def rearrange_array(arr):
    index = 0
    for element in arr:
        if element:
            arr[index] = element
            index += 1
    for i in range(index, len(arr)):
        arr[i] = 0
    return arr

def find_balance_index(array):
    overall_sum = sum(array)
    left_side_sum = 0
    for index, value in enumerate(array):
        overall_sum -= value
        if left_side_sum == overall_sum:
            return index
        left_side_sum += value
    return -1

import cmath

def convert_to_polar_and_rect(a, b):
    complex_num = complex(a, b)
    polar_form = cmath.polar(complex_num)
    rect_form = cmath.rect(2, cmath.pi)
    return (polar_form, rect_form)

def extract_first_and_last(elements):
    result = (elements[0], elements[-1])
    return result

def extract_column_values(matrix, column_index):
    column_values = [row[column_index] for row in matrix]
    return column_values

def calculate_Product(numbers, size):  
    numbers.sort()  
    result = 1  
    for index in range(0, size, 1):  
        if (numbers[index - 1] != numbers[index]):  
            result = result * numbers[index]  
    return result

def filter_non_empty(items):
    filtered_list = [item for item in items if item]
    return filtered_list

import re

def substitute_max_specialchars(input_text, count):
    return re.sub("[ ,.]", ":", input_text, count)

def filter_empty_tuples(input_list):
    filtered_list = [item for item in input_list if not all(element is None for element in item)]
    return str(filtered_list)

def count_elements_in_range(lst, lower_bound, upper_bound):
    counter = 0
    for element in lst:
        if lower_bound <= element <= upper_bound:
            counter += 1
    return counter

def sort_by_frequency(items):  
    frequency_map = {}  
    for key, value in items:  
        frequency_map.setdefault(key, []).append(value)  
    return [(key, *dict.fromkeys(values), len(values))  
            for key, values in frequency_map.items()]

import re

def find_five_letter_words(text: str) -> list:
    """
    Find all five-character-long words in a given string using regex.

    Parameters:
    text (str): The input string to search for five-letter words.

    Returns:
    list: A list of all five-character-long words found in the string.
    """
    # Use regex to find all words that are exactly five characters long
    # \b represents a word boundary, \w{5} matches exactly five word characters
    five_letter_words = re.findall(r'\b\w{5}\b', text)
    
    return five_letter_words

# Example usage
if __name__ == "__main__":
    # Test cases
    test_strings = [
        "Hello world this is a test string with words like apple and zebra.",
        "Short words like cat, dog, and bat are not included.",
        "Five letter words: tiger, lemon, grape, and peach.",
        "No five-letter words here.",
        "Edge cases: 12345, @#$%^, and spaces     ."
    ]

    for test in test_strings:
        result = find_five_letter_words(test)
        print(f"Input: {test}")
        print(f"Five-letter words: {result}")
        print("---")

def generate_sublists(lst: list) -> list[list]:
    """
    Generate all possible sublists of a given list.

    Parameters:
    lst (list): The input list for which sublists are to be generated.

    Returns:
    list[list]: A list containing all possible sublists of the input list.
    """
    sublists = []
    n = len(lst)

    # Iterate over all possible starting indices for sublists
    for start in range(n):
        # Iterate over all possible ending indices for sublists
        for end in range(start + 1, n + 1):
            # Slice the list to get the sublist and add it to the result
            sublists.append(lst[start:end])

    return sublists

# Example usage
if __name__ == "__main__":
    test_cases = [
        [1, 2, 3],  # Normal case
        [],         # Empty list
        [42],       # Single element
        [1, 1, 1],  # List with duplicates
    ]

    for test in test_cases:
        print(f"Input: {test}")
        print("Sublists:")
        sublists = generate_sublists(test)
        for sublist in sublists:
            print(sublist)
        print("---")

def find_common_elements(nested_lists: list) -> list:
    """
    Find common elements across all nested lists.

    Parameters:
    nested_lists (list): A list of nested lists containing elements.

    Returns:
    list: A list of common elements found in all nested lists.
          Returns an empty list if no common elements are found or if input is invalid.
    """
    # Handle edge cases: empty input or no nested lists
    if not nested_lists or not all(isinstance(sublist, list) for sublist in nested_lists):
        return []

    # Use the first sublist as the base for comparison
    common_elements = set(nested_lists[0])

    # Iterate through the remaining sublists and find intersection
    for sublist in nested_lists[1:]:
        common_elements.intersection_update(sublist)
        # If no common elements are left, break early
        if not common_elements:
            break

    # Convert the set back to a list and return
    return list(common_elements)


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [[1, 2, 3], [2, 3, 4], [3, 4, 5]],  # Common element: [3]
        [[1, 2], [3, 4], [5, 6]],           # No common elements
        [[], [1, 2], [1, 2]],               # Empty sublist
        [[1, 1, 2], [1, 2, 3], [1, 2, 4]],  # Common elements: [1, 2]
        [[1]],                              # Single sublist
        [],                                 # Empty input
        [[1, 2], "not a list", [1, 2]],     # Invalid input (non-list element)
    ]

    for test in test_cases:
        result = find_common_elements(test)
        print(f"Input: {test}")
        print(f"Common elements: {result}")
        print("---")


if __name__ == "__main__":
    pass
