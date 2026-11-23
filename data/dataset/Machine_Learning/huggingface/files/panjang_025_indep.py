from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import sys
import joblib
import random
import math
import numpy as np
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler


def max_of_similar_indices(list1, list2):
    """
    Function to find the maximum values at similar indices in two lists of tuples.

    Parameters:
    list1 (list of tuples): The first list of tuples.
    list2 (list of tuples): The second list of tuples.

    Returns:
    list: A list containing the maximum values at each index.
    """
    # Determine the length of the shorter list to avoid index errors
    min_length = min(len(list1), len(list2))
    
    # Initialize an empty list to store the maximum values
    max_values = []
    
    # Iterate through the indices of the shorter list
    for i in range(min_length):
        # Get the tuples from both lists at the current index
        tuple1 = list1[i]
        tuple2 = list2[i]
        
        # Find the maximum values for each position in the tuples
        max_tuple = tuple(max(a, b) for a, b in zip(tuple1, tuple2))
        
        # Append the maximum tuple to the max_values list
        max_values.append(max_tuple)
    
    return max_values


def main():
    # Example input lists of tuples
    list1 = [(1, 5), (3, 8), (7, 2)]
    list2 = [(4, 2), (5, 10), (1, 6)]
    
    # Call the function to find maximum values at similar indices
    result = max_of_similar_indices(list1, list2)
    
    # Print the result
    print(result)


if __name__ == "__main__":
    main()

import re

def match_a_followed_by_bs(input_string: str) -> bool:
    """
    Check if a string matches the pattern 'a' followed by zero or more 'b's.

    Parameters:
    input_string (str): The string to be checked.

    Returns:
    bool: True if the string matches the pattern, False otherwise.
    """
    # Define the regex pattern: 'a' followed by zero or more 'b's
    pattern = r'^ab*$'
    
    # Use re.match to check if the entire string matches the pattern
    if re.match(pattern, input_string):
        return True
    else:
        return False

# Test cases
if __name__ == "__main__":
    test_cases = [
        "a",       # Valid: 'a' followed by zero 'b's
        "ab",      # Valid: 'a' followed by one 'b'
        "abb",     # Valid: 'a' followed by two 'b's
        "ac",      # Invalid: 'a' followed by 'c'
        "b",       # Invalid: starts with 'b'
        "aab",     # Invalid: two 'a's
        "",        # Invalid: empty string
        "abbbbb",  # Valid: 'a' followed by multiple 'b's
    ]

    for test in test_cases:
        result = match_a_followed_by_bs(test)
        print(f"Input: '{test}' -> Match: {result}")

import heapq

def nth_smart_number(n):
    """
    Function to find the n-th smart number, which is defined as
    a number of the form 2^i * 3^j * 5^k where i, j, k are non-negative integers.
    
    Parameters:
    n (int): The position in the sequence of smart numbers to find.
    
    Returns:
    int: The n-th smart number.
    """
    
    # Initialize a min-heap to store the smart numbers
    min_heap = []
    # Set to keep track of the generated smart numbers to avoid duplicates
    generated_numbers = set()
    
    # The first smart number is 1
    heapq.heappush(min_heap, 1)
    generated_numbers.add(1)
    
    # Initialize the current smart number
    current_smart_number = 1
    
    # Generate smart numbers until we reach the n-th one
    for _ in range(n):
        # Get the smallest number from the heap
        current_smart_number = heapq.heappop(min_heap)
        
        # Generate the next smart numbers by multiplying with 2, 3, and 5
        for factor in [2, 3, 5]:
            new_smart_number = current_smart_number * factor
            
            # Only add the new number if it hasn't been generated before
            if new_smart_number not in generated_numbers:
                heapq.heappush(min_heap, new_smart_number)
                generated_numbers.add(new_smart_number)
    
    return current_smart_number

def main():
    n = 10  # Change this value to find a different n-th smart number
    result = nth_smart_number(n)
    print(f"The {n}-th smart number is: {result}")

if __name__ == "__main__":
    main()

import re

def match_a_followed_by_bs(input_string: str) -> bool:
    """
    Check if a string has an 'a' followed by one or more 'b's.

    Parameters:
    input_string (str): The string to be checked.

    Returns:
    bool: True if the string matches the pattern, False otherwise.
    """
    # Define the regular expression pattern: 'a' followed by one or more 'b's
    pattern = r'ab+'

    # Use re.match to check if the pattern matches the input string
    # re.match checks for a match only at the beginning of the string
    if re.match(pattern, input_string):
        return True
    else:
        return False

# Example usage
if __name__ == "__main__":
    test_cases = [
        "ab",       # Valid: 'a' followed by one 'b'
        "abb",      # Valid: 'a' followed by two 'b's
        "a",        # Invalid: 'a' not followed by any 'b'
        "ac",       # Invalid: 'a' followed by 'c', not 'b'
        "b",        # Invalid: no 'a' present
        "aabbb",    # Valid: 'a' followed by multiple 'b's
        "abab",     # Invalid: 'a' followed by 'b', but pattern is interrupted
        "abc",      # Invalid: 'a' followed by 'b', but extra 'c' at the end
        ""          # Invalid: empty string
    ]

    for test in test_cases:
        result = match_a_followed_by_bs(test)
        print(f"Input: '{test}'")
        print(f"Match: {result}")
        print("---")


if __name__ == "__main__":
    pass
