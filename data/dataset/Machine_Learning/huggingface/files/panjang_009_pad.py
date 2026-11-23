import joblib
import math
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
import sys
import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import json


import math

def calculate_sphere_volume(radius):
    sphere_volume = (4/3) * math.pi * radius ** 3
    return sphere_volume

def count_occurrences(tuple_data, target):
    total = 0
    for item in tuple_data:
        if (item == target):
            total = total + 1
    return total

def sum_of_fifth_powers(num):
    total = 0
    for j in range(1, num + 1):
        total = total + (j * j * j * j * j)
    return total

def is_keith_number(num):  
    digits = []  
    temp_num = num  
    count = 0  
    while (temp_num > 0):  
        digits.append(temp_num % 10)  
        temp_num = int(temp_num / 10)  
        count += 1  
    digits.reverse()  
    next_value = 0  
    index = count  
    while (next_value < num):  
        next_value = 0  
        for j in range(1, count + 1):  
            next_value += digits[index - j]  
        digits.append(next_value)  
        index += 1  
    return (next_value == num)

def get_nth_column(matrix, column_index):
    column_values = [row[column_index] for row in matrix]
    return column_values

def transform_to_nested_dict(list1, list2, list3):
    nested_dict = [{key: {value: data}} for (key, value, data) in zip(list1, list2, list3)]
    return nested_dict

def convert_str_to_tuple(input_str):
    result = tuple(int(value) for value in input_str.replace('(', '').replace(')', '').replace('...', '').split(', '))
    return result

def check_three_values(a, b, c):
    unique_values = set([a, b, c])
    if len(unique_values) == 3:
        return 0
    else:
        return (4 - len(unique_values))

import re

def replace_characters(input_string):
    return re.sub("[ ,.]", ":", input_string)

def check_Parity(number):  
    temp = number ^ (number >> 1)  
    temp = temp ^ (temp >> 2)  
    temp = temp ^ (temp >> 4)  
    temp = temp ^ (temp >> 8)  
    temp = temp ^ (temp >> 16)  
    if (temp & 1):  
        return "Odd Parity"  
    return "Even Parity"

def check_word_in_sentence(text, target_word):
    words = text.split(" ")
    for w in words:
        if w == target_word:
            return True
    return False

def check_pattern_match(items, designs):
    if len(items) != len(designs):
        return False
    
    mapping = {}
    design_set = set()
    item_set = set()
    
    for idx in range(len(designs)):
        design_set.add(designs[idx])
        item_set.add(items[idx])
        if designs[idx] not in mapping.keys():
            mapping[designs[idx]] = []
        
        values = mapping[designs[idx]]
        values.append(items[idx])
        mapping[designs[idx]] = values
    
    if len(design_set) != len(item_set):
        return False
    
    for val_list in mapping.values():
        for i in range(len(val_list) - 1):
            if val_list[i] != val_list[i + 1]:
                return False
    
    return True

def find_parabola_vertex(a: float, b: float, c: float) -> tuple[float, float] | None:
    """
    Find the vertex of a parabola given its coefficients in the form y = ax^2 + bx + c.

    Parameters:
    a (float): Coefficient of x^2.
    b (float): Coefficient of x.
    c (float): Constant term.

    Returns:
    tuple[float, float] | None: The vertex as a tuple (x, y), or None if the input is invalid.
    """
    # Handle invalid input (non-numeric values)
    if not all(isinstance(coeff, (int, float)) for coeff in [a, b, c]):
        print("Error: All coefficients must be numeric.")
        return None

    # Handle the case where a is zero (not a parabola)
    if a == 0:
        print("Error: Coefficient 'a' cannot be zero for a parabola.")
        return None

    # Calculate the x-coordinate of the vertex
    x_vertex = -b / (2 * a)

    # Calculate the y-coordinate of the vertex by substituting x_vertex into the equation
    y_vertex = a * (x_vertex ** 2) + b * x_vertex + c

    return (x_vertex, y_vertex)

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (1, -3, 2),  # Normal parabola
        (2, 4, -6),  # Another normal parabola
        (0, 3, 4),   # Invalid case (a = 0)
        (1, "a", 3), # Invalid case (non-numeric input)
        (-1, 2, 3),  # Parabola opening downward
    ]

    for a, b, c in test_cases:
        vertex = find_parabola_vertex(a, b, c)
        if vertex:
            print(f"Parabola y = {a}x^2 + {b}x + {c} has vertex at: {vertex}")
        else:
            print(f"Invalid input for parabola y = {a}x^2 + {b}x + {c}")

import re

def find_lowercase_sequences_with_underscore(text: str) -> list:
    """
    Find sequences of lowercase letters joined with an underscore in a given string.

    Parameters:
    text (str): The input string to search for sequences.

    Returns:
    list: A list of all matching sequences found in the input string.
    """
    # Define a regular expression pattern to match sequences of lowercase letters joined with an underscore
    pattern = r'\b[a-z]+_[a-z]+\b'

    # Use the re.findall() function to find all matches in the input text
    matches = re.findall(pattern, text)

    return matches

# Example usage
if __name__ == "__main__":
    # Test cases
    test_strings = [
        "hello_world",  # Single match
        "this_is_a_test_string",  # Multiple matches
        "no_underscore",  # No match (no underscore)
        "UPPER_CASE",  # No match (uppercase letters)
        "123_abc",  # No match (digits)
        "abc_def_ghi",  # Multiple matches
        "abc_def_123",  # Partial match (digits at the end)
        "abc_def_",  # No match (underscore at the end)
        "_abc_def",  # No match (underscore at the start)
    ]

    for test in test_strings:
        result = find_lowercase_sequences_with_underscore(test)
        print(f"Input: {test}")
        print(f"Matches: {result}")
        print("---")


if __name__ == "__main__":
    pass
