import random
import numpy as np
from sklearn.linear_model import LogisticRegression
import pandas as pd
import sys
import json
from sklearn.preprocessing import StandardScaler
import os
from pathlib import Path
from sklearn.pipeline import Pipeline
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def extract_elements(two_d_list, specified_element):
    """
    Extracts all occurrences of the specified element from a two-dimensional list.

    Parameters:
    two_d_list (list of list): The two-dimensional list to search through.
    specified_element: The element to be extracted from the list.

    Returns:
    list: A list containing all occurrences of the specified element.
    """
    # Initialize an empty list to hold the extracted elements
    extracted_elements = []

    # Iterate through each sub-list in the two-dimensional list
    for sub_list in two_d_list:
        # Check if the specified element exists in the current sub-list
        if specified_element in sub_list:
            # If it exists, append it to the result list
            extracted_elements.extend([item for item in sub_list if item == specified_element])
    
    # Return the list of extracted elements
    return extracted_elements

def main():
    # Define a sample two-dimensional list
    sample_list = [
        [1, 2, 3],
        [4, 5, 1],
        [1, 6, 7],
        [8, 1, 9]
    ]
    
    # Specify the element to be extracted
    specified_element = 1
    
    # Call the function and print the results
    result = extract_elements(sample_list, specified_element)
    print(f"Extracted elements: {result}")

if __name__ == "__main__":
    main()

import re

def split_with_multiple_delimiters(text: str, delimiters: list) -> list:
    """
    Splits a string using multiple delimiters specified in a list.

    Parameters:
    text (str): The input string to be split.
    delimiters (list): A list of delimiter strings.

    Returns:
    list: A list of substrings after splitting the input string.
    """
    # Handle edge cases: empty string or no delimiters
    if not text:
        return []
    if not delimiters:
        return [text]

    # Create a regex pattern by joining the delimiters with the '|' (OR) operator
    # Escape special regex characters in delimiters using re.escape()
    pattern = '|'.join(re.escape(delimiter) for delimiter in delimiters)

    # Use re.split() to split the text based on the compiled pattern
    result = re.split(pattern, text)

    # Remove empty strings from the result (caused by consecutive delimiters)
    result = [part for part in result if part]

    return result

# Example usage
if __name__ == "__main__":
    # Test cases
    test_string = "Hello,world!This-is:a.test"
    delimiters = [",", "!", "-", ":", "."]

    print("Input string:", test_string)
    print("Delimiters:", delimiters)
    print("Split result:", split_with_multiple_delimiters(test_string, delimiters))

    # Edge case: empty string
    print("Empty string result:", split_with_multiple_delimiters("", delimiters))

    # Edge case: no delimiters
    print("No delimiters result:", split_with_multiple_delimiters(test_string, []))

def longest_common_prefix(strs: list[str]) -> str:
    """
    Find the longest common prefix among a list of strings.

    Parameters:
    strs (list[str]): A list of strings to compare.

    Returns:
    str: The longest common prefix, or an empty string if none exists.
    """
    # Handle edge case: empty list
    if not strs:
        return ""

    # Sort the list to make it easier to compare the first and last strings
    strs.sort()

    # Compare the first and last strings in the sorted list
    first = strs[0]
    last = strs[-1]

    # Initialize the prefix
    prefix = ""

    # Iterate through the characters of the first string
    for i in range(len(first)):
        # If characters match, add to the prefix
        if i < len(last) and first[i] == last[i]:
            prefix += first[i]
        else:
            # Stop if characters don't match
            break

    return prefix


# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        ["flower", "flow", "flight"],  # Normal case
        ["dog", "racecar", "car"],     # No common prefix
        ["", "abc", "def"],            # Empty string in list
        ["abc", "abc", "abc"],         # All strings are the same
        [],                            # Empty list
        ["prefix", "pre", "preference"] # Partial match
    ]

    for test in test_cases:
        result = longest_common_prefix(test)
        print(f"Input: {test}")
        print(f"Longest common prefix: '{result}'")
        print("---")


if __name__ == "__main__":
    pass
