import random
from collections import Counter
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
import os
import pandas as pd
from sklearn.model_selection import train_test_split
import json


def calculate_total(dictionary):
    """
    Calculate the sum of all values in a dictionary.
    :param dictionary: The dictionary containing numeric values
    :return: The sum of all values
    """
    return sum(dictionary.values())

from collections import defaultdict

def count_variable(a, b, c, d):
    # Use a dictionary to count occurrences of each value
    counts = defaultdict(int)
    counts[a] += 1
    counts[b] += 1
    counts[c] += 1
    counts[d] += 1
    
    # Generate a list of elements based on their counts
    result = []
    for key, value in counts.items():
        result.extend([key] * value)
    
    return result

def check_duplicates(arr):
    """
    Check if there are duplicate elements in the array.
    :param arr: The input array to check for duplicates
    :return: True if duplicates exist, False otherwise
    """
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] == arr[j]:
                return True
    return False

def calculate_range(numbers):
    """
    Calculate the difference between the maximum and minimum values in a list.
    :param numbers: List of integers
    :return: The range of the list
    """
    if not numbers:
        return 0
    sorted_nums = sorted(numbers)
    return sorted_nums[-1] - sorted_nums[0]

def max_difference(test_list):
    """
    Calculate the maximum difference between pairs in a list.
    :param test_list: List of tuples containing pairs of numbers
    :return: Maximum absolute difference
    """
    max_diff = 0
    for pair in test_list:
        diff = abs(pair[1] - pair[0])
        if diff > max_diff:
            max_diff = diff
    return max_diff

def count_pairs(arr, target_sum):
    """
    Count the number of pairs in the array that add up to the target sum.
    :param arr: The input array of integers
    :param target_sum: The target sum to find pairs for
    :return: The count of pairs that add up to the target sum
    """
    # Use a dictionary to store the frequency of elements
    freq = {}
    pair_count = 0

    # Iterate through the array
    for num in arr:
        # Calculate the complement needed to reach the target sum
        complement = target_sum - num
        # If the complement exists in the frequency dictionary, increment the pair count
        if complement in freq:
            pair_count += freq[complement]
        # Update the frequency of the current number
        freq[num] = freq.get(num, 0) + 1

    return pair_count

def list_to_number(lst):
    """
    Convert a list of digits into a single integer.
    :param lst: List of digits
    :return: Integer formed by concatenating the digits
    """
    result = 0
    for digit in lst:
        result = result * 10 + digit
    return result

def remove_kth_element(lst, k):
    """
    Remove the k-th element from the list using list comprehension.
    :param lst: The input list
    :param k: The position of the element to remove (1-based index)
    :return: The list with the k-th element removed
    """
    return [lst[i] for i in range(len(lst)) if i != k - 1]

def calculate_diameter(radius):
    """
    Calculate the diameter of a circle using a different approach.
    :param radius: The radius of the circle
    :return: The diameter of the circle
    """
    return radius + radius

def maximum(a, b):
    """
    Find the maximum of two numbers using a different approach.
    :param a: First number
    :param b: Second number
    :return: The larger of the two numbers
    """
    return a if (a - b) >= 0 else b

def clean_string(input_str):
    """
    Remove all non-alphanumeric characters from the input string.
    :param input_str: The string to be cleaned
    :return: The cleaned string
    """
    cleaned = ''.join(char for char in input_str if char.isalnum())
    return cleaned

def count_unset_bits(num):
    """
    Count the number of unset (0) bits in the binary representation of a number.
    :param num: The number to count unset bits for
    :return: The count of unset bits
    """
    binary_str = bin(num)[2:]  # Convert the number to binary string
    return binary_str.count('0')  # Count the number of '0's in the binary string

import re

def categorize_characters(text):
    """
    Categorize characters in a string into uppercase, lowercase, numerical, and special characters.
    :param text: The input string to analyze
    :return: A tuple containing lists of categorized characters
    """
    categories = {
        'uppercase': [],
        'lowercase': [],
        'numerical': [],
        'special': []
    }

    for char in text:
        if char.isupper():
            categories['uppercase'].append(char)
        elif char.islower():
            categories['lowercase'].append(char)
        elif char.isdigit():
            categories['numerical'].append(char)
        elif re.match(r"[, .!?]", char):
            categories['special'].append(char)

    return categories['uppercase'], categories['lowercase'], categories['numerical'], categories['special']

def determine_season(month, day):
    """
    Determine the season based on the month and day.
    :param month: The month as a string
    :param day: The day as an integer
    :return: The season as a string
    """
    season_map = {
        'winter': ('January', 'February', 'March'),
        'spring': ('April', 'May', 'June'),
        'summer': ('July', 'August', 'September'),
        'autumn': ('October', 'November', 'December')
    }
    
    # Determine the base season
    for season, months in season_map.items():
        if month in months:
            current_season = season
            break
    
    # Adjust season based on specific dates
    if month == 'March' and day > 19:
        current_season = 'spring'
    elif month == 'June' and day > 20:
        current_season = 'summer'
    elif month == 'September' and day > 21:
        current_season = 'autumn'
    elif month == 'December' and day > 20:
        current_season = 'winter'
    
    return current_season

def harmonic_sum(n):
    """
    Calculate the harmonic sum of a number using iteration.
    :param n: The number to calculate the harmonic sum for
    :return: The harmonic sum of n
    """
    total = 0
    for i in range(1, n + 1):
        total += 1 / i
    return total

import re

def find_pattern_in_text(input_text):
    """
    Check if the input text contains a pattern of 'a' followed by 2 or 3 'b's.
    :param input_text: The text to search for the pattern
    :return: A message indicating whether the pattern was found
    """
    pattern = re.compile(r'a(bb|bbb)')
    match = pattern.search(input_text)
    return 'Found a match!' if match else 'Not matched!'

def add_K_element(test_list, K):
    result = []
    for sub in test_list:
        modified_sub = []
        for j in sub:
            modified_sub.append(j + K)
        result.append(tuple(modified_sub))
    return result

def calculate_tetrahedral(num):
    """
    Calculate the tetrahedral number using a different approach.
    :param num: The integer to calculate the tetrahedral number for
    :return: The tetrahedral number
    """
    total = 0
    for i in range(1, num + 1):
        total += (i * (i + 1)) // 2
    return total

def move_numbers_to_end(s: str) -> str:
    """
    Move all numeric characters to the end of the string while preserving the order of non-numeric characters.

    Parameters:
    s (str): The input string.

    Returns:
    str: The modified string with numbers moved to the end.
    """
    # Initialize two empty strings to separate non-numeric and numeric characters
    non_numeric = ""
    numeric = ""

    # Iterate through each character in the string
    for char in s:
        if char.isdigit():  # Check if the character is a digit
            numeric += char
        else:
            non_numeric += char

    # Concatenate non-numeric characters first, followed by numeric characters
    return non_numeric + numeric

# Test cases
if __name__ == "__main__":
    test_cases = [
        "abc123",          # Normal case
        "123abc",          # Numbers at the beginning
        "a1b2c3",          # Numbers interspersed
        "abc",             # No numbers
        "123",             # Only numbers
        "",                # Empty string
        "!@#123abc",       # Special characters
        "a1 b2 c3",        # Spaces included
    ]

    for test in test_cases:
        result = move_numbers_to_end(test)
        print(f"Input: '{test}'")
        print(f"Output: '{result}'")
        print("---")

def get_element_frequency(elements: list) -> dict:
    """
    Calculate the frequency of each unique element in a list.

    Parameters:
    elements (list): A list of elements (can be of any hashable type).

    Returns:
    dict: A dictionary where keys are the unique elements and values are their frequencies.
    """
    # Initialize an empty dictionary to store frequencies
    frequency_dict = {}

    # Iterate through each element in the list
    for element in elements:
        # If the element is already in the dictionary, increment its count
        if element in frequency_dict:
            frequency_dict[element] += 1
        # Otherwise, add the element to the dictionary with a count of 1
        else:
            frequency_dict[element] = 1

    return frequency_dict


# Example usage and testing
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        [1, 2, 2, 3, 3, 3],  # Normal case with integers
        ["apple", "banana", "apple", "orange"],  # Strings
        [],  # Empty list
        [1, 1, 1, 1],  # All elements are the same
        [True, False, True],  # Boolean values
        [1, "apple", 1, "apple", 2]  # Mixed types
    ]

    for test in test_cases:
        result = get_element_frequency(test)
        print(f"Input: {test}")
        print(f"Frequency: {result}")
        print("---")


if __name__ == "__main__":
    pass
