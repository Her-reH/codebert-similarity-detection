from sklearn.pipeline import Pipeline
import json
import pandas as pd
import numpy as np
from collections import Counter
import os
from pathlib import Path
import sys


import math

def even_binomial_Coeff_Sum(n):
    # Calculate the sum of even binomial coefficients
    power = n - 1
    result = 1 << power
    return result

def check_subset_list(list1, list2):
    exist = True
    l1, l2 = list1[0], list2[0]
    
    for i in list2:
        if i not in list1:
            exist = False
    
    return exist

def binary_search(item_list, item):
    found = False
    last = len(item_list) - 1
    first = 0
    
    while not found and first <= last:
        mid = (first + last) // 2
        
        if item_list[mid] == item:
            found = True
        elif item < item_list[mid]:
            last = mid - 1
        else:
            first = mid + 1
    
    return found

import re

def extract_max(input):
    # Find all numbers in the input string
    numbers = re.findall('\d+', input)
    
    # Convert the list of strings to integers
    numbers = list(map(int, numbers))
    
    # Return the maximum number from the list
    return max(numbers)

def find_first_occurrence(A, x):
    (left, right) = (0, len(A) - 1)
    result = -1

    while left <= right:
        mid = (left + right) // 2

        if x < A[mid]:
            right = mid - 1
        elif x == A[mid]:
            result = mid
            right = mid - 1
        else:
            left = mid + 1

    return result

def is_undulating(n):
    # Check if the length is too short to be undulating
    if len(n) <= 2:
        return False
    
    # Iterate through the string to check the undulating pattern
    for i in range(len(n) - 2):
        if n[i] != n[i + 2]:
            return False
    
    # If all checks pass, the number is undulating
    return True

def listify_list(list1):
    transformed = map(list, list1)
    result = list(transformed)
    return result

def cube_nums(nums):
    # Create a new list to store the cubed numbers
    cubed_list = []
    
    # Iterate through the input list and cube each number
    for num in nums:
        cubed_list.append(num ** 3)
    
    # Return the list of cubed numbers
    return cubed_list

def merge(lst):
    # First, transpose the list of lists
    transposed = zip(*lst)
    # Convert each tuple in the transposed result to a list
    merged = [list(item) for item in transposed]
    return merged

def count_charac(input_string):
    character_count = 0
    for character in input_string:
        character_count += 1
    return character_count

def remove_tuples(test_list, K):
    filtered_list = []
    for ele in test_list:
        if len(ele) != K:
            filtered_list.append(ele)
    return filtered_list

def sum_even_odd(list1):
    # Find the first odd number in the list
    first_odd = next((el for el in list1 if el % 2 != 0), -1)
    # Find the first even number in the list
    first_even = next((el for el in list1 if el % 2 == 0), -1)
    # Return the sum of the first even and first odd numbers
    return first_even + first_odd

def solution(a, b, n):
    i = 0
    while i * a <= n:
        remainder = n - (i * a)
        if remainder % b == 0:
            y_value = int(remainder / b)
            return ("x = ", i, ", y = ", y_value)
        i += 1
    return ("No solution")

def remove_lowercase_substrings(input_string: str) -> str:
    """
    Removes all lowercase substrings from a given string.

    Parameters:
    input_string (str): The input string from which lowercase substrings will be removed.

    Returns:
    str: The modified string with all lowercase substrings removed.
    """
    # Initialize an empty list to store non-lowercase characters
    result = []

    # Iterate through each character in the input string
    for char in input_string:
        # Check if the character is not lowercase
        if not char.islower():
            result.append(char)  # Add the character to the result list

    # Join the characters in the result list into a single string
    return ''.join(result)

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        "Hello World!",  # Mixed case
        "PYTHON",        # All uppercase
        "lowercase",     # All lowercase
        "123!@#",        # No letters
        "",              # Empty string
        "MixedCase123"   # Mixed case with numbers
    ]

    # Run the function on each test case and print the results
    for test in test_cases:
        result = remove_lowercase_substrings(test)
        print(f"Input: '{test}'")
        print(f"Output: '{result}'")
        print("---")

import re

def match_word_at_end(text: str, word: str) -> bool:
    """
    Check if a word appears at the end of a string, with optional punctuation.

    Parameters:
    text (str): The input string to search in.
    word (str): The word to match at the end of the string.

    Returns:
    bool: True if the word is found at the end of the string (with optional punctuation), False otherwise.
    """
    # Use a regular expression to match the word at the end of the string
    # \b ensures it's a whole word, \W* allows for optional punctuation, and $ ensures it's at the end
    pattern = rf"\b{re.escape(word)}\W*$"
    return bool(re.search(pattern, text, re.IGNORECASE))

# Example usage
if __name__ == "__main__":
    test_cases = [
        ("Hello world!", "world"),  # Match with punctuation
        ("This is a test", "test"),  # Match without punctuation
        ("Python is fun.", "fun"),   # Match with punctuation
        ("Hello world", "hello"),    # Match case-insensitive
        ("Hello world", "planet"),   # No match
        ("Hello world!", "worlds"),  # No match (partial word)
        ("Hello world!", "world!!"), # No match (extra punctuation)
        ("", "word"),                # Empty string
        ("Hello world", ""),         # Empty word
    ]

    for text, word in test_cases:
        result = match_word_at_end(text, word)
        print(f"Text: '{text}', Word: '{word}' -> Match: {result}")


if __name__ == "__main__":
    pass
