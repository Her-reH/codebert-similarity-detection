from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from sklearn.preprocessing import StandardScaler
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import os
from sklearn.pipeline import Pipeline


def sort_tuples_by_last_element(tuples_list: list) -> list:
    """
    Sort a list of tuples in increasing order by the last element in each tuple.

    Parameters:
    tuples_list (list): A list of tuples to be sorted.

    Returns:
    list: A sorted list of tuples based on the last element in each tuple.
    """
    # Handle edge case: if the input list is empty or contains only one tuple
    if not tuples_list or len(tuples_list) == 1:
        return tuples_list

    # Use the sorted() function with a custom key to sort by the last element
    # The key parameter specifies a function to extract the sorting key (last element in this case)
    sorted_list = sorted(tuples_list, key=lambda x: x[-1])

    return sorted_list

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [(1, 3), (4, 2), (2, 8)],  # Normal case
        [],                         # Empty list
        [(5,)],                     # Single tuple with one element
        [(1, 2), (3, 2), (4, 2)],   # Tuples with the same last element
        [(9, 1), (3, 5), (7, 3)]    # Another normal case
    ]

    for test in test_cases:
        result = sort_tuples_by_last_element(test)
        print(f"Input: {test}")
        print(f"Sorted: {result}")
        print("---")

import re

def starts_with_vowel(input_string: str) -> bool:
    """
    Check if the given string starts with a vowel using regex.

    Parameters:
    input_string (str): The string to check.

    Returns:
    bool: True if the string starts with a vowel, False otherwise.
    """
    # Use regex to match a vowel at the start of the string
    # ^ asserts the position at the start of the string
    # [aeiouAEIOU] matches any vowel (case-insensitive)
    if re.match(r'^[aeiouAEIOU]', input_string):
        return True
    return False

# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        "apple",    # Starts with a vowel
        "Banana",   # Starts with a consonant
        "orange",   # Starts with a vowel
        "123apple", # Starts with a number
        "",         # Empty string
        "Umbrella", # Starts with a vowel (uppercase)
        "sky"       # Starts with a consonant
    ]

    for test in test_cases:
        result = starts_with_vowel(test)
        print(f"Input: '{test}'")
        print(f"Starts with vowel: {result}")
        print("---")

def find_common_first_element(tuples_list):
    """
    This function takes a list of tuples and returns the first element 
    that is common across all the tuples. If there is no common element, 
    it returns None.
    
    Parameters:
    tuples_list (list of tuples): A list containing tuples.
    
    Returns:
    The common first element if exists, else None.
    """
    
    # Check if the list is empty
    if not tuples_list:
        return None
    
    # Initialize a set with the first element of the first tuple
    common_first_elements = {tuples_list[0][0]}
    
    # Iterate through the list of tuples starting from the second tuple
    for tup in tuples_list[1:]:
        # If the tuple is not empty, update the set with the current first element
        if tup:
            current_first_element = tup[0]
            # Keep only the common elements
            common_first_elements.intersection_update({current_first_element})
        
        # If no common elements remain, return None early
        if not common_first_elements:
            return None
    
    # Return the common element if exists, else None
    return common_first_elements.pop() if common_first_elements else None

# Example usage
def main():
    tuples_list = [(1, 2), (1, 3), (1, 4), (1, 5)]
    result = find_common_first_element(tuples_list)
    print(f"The common first element is: {result}")

    # Test with no common first element
    tuples_list_no_common = [(1, 2), (2, 3), (3, 4)]
    result_no_common = find_common_first_element(tuples_list_no_common)
    print(f"The common first element is: {result_no_common}")

    # Test with empty list
    empty_list = []
    result_empty = find_common_first_element(empty_list)
    print(f"The common first element is: {result_empty}")

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
