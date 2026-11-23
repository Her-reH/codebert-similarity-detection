from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from collections import Counter
import pandas as pd
import matplotlib.pyplot as plt
import json
import random
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
import sys
import math


def Count_Vowels(text, vowel_set): 
    result = [char for char in text if char in vowel_set] 
    return len(result)

from itertools import groupby

def remove_duplicates(sequence):
    return [element for element, group in groupby(sequence)]

def count_even_pairs(arr, size):
    even_count = 0
    for first in range(0, size):
        for second in range(first + 1, size):
            if ((arr[first] ^ arr[second]) % 2 == 0):
                even_count += 1
    return even_count

def set_even_bits(num):
    counter = 0
    result = 0
    temp_num = num
    while temp_num > 0:
        if counter % 2 == 1:
            result |= (1 << counter)
        counter += 1
        temp_num >>= 1
    return num | result

def calculate_parallelogram_perimeter(base, height):
    perimeter = 2 * (base * height)
    return perimeter

def calculate_rectangle_perimeter(length, breadth):
    perimeter_value = 2 * (length + breadth)
    return perimeter_value

def count_Odd_Pairs(array, size):
    oddCount = 0
    for firstIndex in range(0, size):
        for secondIndex in range(firstIndex + 1, size):
            if ((array[firstIndex] ^ array[secondIndex]) % 2 != 0):
                oddCount += 1
    return oddCount

def jacobsthal_sequence(index):
    sequence = [0] * (index + 1)
    sequence[0] = 0
    sequence[1] = 1
    for j in range(2, index + 1):
        sequence[j] = sequence[j - 1] + 2 * sequence[j - 2]
    return sequence[index]

def count_Rotations(s):  
    concatenated = s + s  
    length = len(s)  
    for idx in range(1, length + 1):  
        rotation = concatenated[idx: idx + length]  
        if (s == rotation):  
            return idx  
    return length

def subtract_tuples(input_tuple1, input_tuple2):
    result = tuple(tuple(x - y for x, y in zip(sub_tuple1, sub_tuple2))
                   for sub_tuple1, sub_tuple2 in zip(input_tuple1, input_tuple2))
    return result

def longest_uppercase_sequence(input_str):  
    current_count = 0  
    max_count = 0  
    for i in range(len(input_str)):  
        if input_str[i].isupper():  
            current_count += 1  
        else:  
            max_count = current_count  
            current_count = 0  
    if input_str[-1].isupper():  
        max_count = current_count  
    return max_count

def calculate_electricity_bill(kwh):
    if kwh < 50:
        cost = kwh * 2.60
        additional_charge = 25
    elif kwh <= 100:
        cost = 130 + ((kwh - 50) * 3.25)
        additional_charge = 35
    elif kwh <= 200:
        cost = 130 + 162.50 + ((kwh - 100) * 5.26)
        additional_charge = 45
    else:
        cost = 130 + 162.50 + 526 + ((kwh - 200) * 8.45)
        additional_charge = 75
    total_bill = cost + additional_charge
    return total_bill

def create_empty_list(size):
    new_list = [{} for _ in range(size)]
    return new_list

def flip_sort(elements):
    size = len(elements)
    while size > 1:
        max_idx = elements.index(max(elements[0:size]))
        elements = elements[max_idx::-1] + elements[max_idx+1:len(elements)]
        elements = elements[size-1::-1] + elements[size:len(elements)]
        size -= 1
    return elements

def search_literals_in_string(main_string: str, literals: list) -> dict:
    """
    Search for literal strings in a main string and return their presence as a dictionary.

    Parameters:
    main_string (str): The string in which to search for literals.
    literals (list): A list of strings to search for in the main string.

    Returns:
    dict: A dictionary where keys are the literals and values are booleans indicating their presence.
    """
    # Initialize a dictionary to store the results
    results = {}

    # Iterate through each literal in the list
    for literal in literals:
        # Check if the literal is present in the main string
        results[literal] = literal in main_string

    return results


# Example usage
if __name__ == "__main__":
    # Test cases
    main_string = "The quick brown fox jumps over the lazy dog."
    literals = ["fox", "dog", "cat", "quick"]

    # Call the function and print the results
    results = search_literals_in_string(main_string, literals)
    print("Search Results:")
    for literal, found in results.items():
        print(f"'{literal}': {'Found' if found else 'Not Found'}")

def split_string_to_characters(input_string):
    """
    This function takes a string as input and returns a list of its characters.

    Parameters:
    input_string (str): The string to be split into characters.

    Returns:
    list: A list containing each character of the input string.
    """
    
    # Check if the input is a valid string
    if not isinstance(input_string, str):
        raise ValueError("Input must be a string.")
    
    # Use list comprehension to create a list of characters
    characters = [char for char in input_string]
    
    return characters


def main():
    # Example usage of the function
    sample_string = "Hello, World!"
    characters = split_string_to_characters(sample_string)
    
    print("Original String:", sample_string)
    print("Characters:", characters)


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
