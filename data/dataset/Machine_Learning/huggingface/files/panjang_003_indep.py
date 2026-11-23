from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import math
import numpy as np
from pathlib import Path
import pandas as pd
import os


import math

def count_rectangles_in_circle(r: int) -> int:
    """
    Count the number of rectangles that can fit inside a circle of radius r.

    Parameters:
    r (int): The radius of the circle.

    Returns:
    int: The number of rectangles that fit inside the circle.
    """
    if r <= 0:
        return 0  # No rectangles can fit if radius is non-positive

    count = 0
    max_side = 2 * r  # Maximum possible side length of a rectangle

    # Iterate over all possible widths and heights
    for w in range(1, max_side + 1):
        for h in range(1, max_side + 1):
            # Check if the rectangle fits inside the circle
            if math.sqrt(w**2 + h**2) <= 2 * r:
                count += 1

    return count

# Test cases
if __name__ == "__main__":
    test_radii = [0, 1, 2, 3, 5]
    for radius in test_radii:
        result = count_rectangles_in_circle(radius)
        print(f"Radius: {radius}, Rectangles: {result}")

def all_elements_same_type(t: tuple) -> bool:
    """
    Check if all elements in the given tuple have the same data type.

    Parameters:
    t (tuple): The tuple to be checked.

    Returns:
    bool: True if all elements have the same data type, False otherwise.
    """
    # Handle edge case: empty tuple
    if not t:
        return True  # An empty tuple is considered to have the same type

    # Get the type of the first element
    first_type = type(t[0])

    # Compare the type of each element with the first element's type
    for element in t:
        if type(element) != first_type:
            return False  # Found an element with a different type

    return True  # All elements have the same type


# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        (1, 2, 3),               # All integers
        ("a", "b", "c"),         # All strings
        (1.0, 2.0, 3.0),         # All floats
        (1, "a", 3.0),           # Mixed types
        (),                      # Empty tuple
        (True, False, True),     # All booleans
        ([1, 2], [3, 4], [5]),   # All lists
        (1, 2, "3"),             # Mixed types
    ]

    for test in test_cases:
        result = all_elements_same_type(test)
        print(f"Input: {test}")
        print(f"All elements same type? {result}")
        print("---")

import re

def match_pattern(s: str) -> bool:
    """
    Check if a string matches the pattern: starts with 'a', followed by anything, and ends with 'b'.

    Parameters:
    s (str): The input string to check.

    Returns:
    bool: True if the string matches the pattern, False otherwise.
    """
    # Use a regular expression to match the pattern
    # ^a: starts with 'a'
    # .*: followed by any number of characters (including none)
    # b$: ends with 'b'
    pattern = r'^a.*b$'
    return bool(re.match(pattern, s))

# Test cases to verify the solution
if __name__ == "__main__":
    test_cases = [
        "aab",       # Valid: starts with 'a', ends with 'b'
        "acb",       # Valid: starts with 'a', ends with 'b'
        "ab",        # Valid: starts with 'a', ends with 'b'
        "a123b",     # Valid: starts with 'a', ends with 'b'
        "b",         # Invalid: does not start with 'a'
        "a",         # Invalid: does not end with 'b'
        "abc",       # Invalid: does not end with 'b'
        "",          # Invalid: empty string
        "aabb",      # Valid: starts with 'a', ends with 'b'
        "aabbb"      # Valid: starts with 'a', ends with 'b'
    ]

    for test in test_cases:
        result = match_pattern(test)
        print(f"Input: '{test}' -> Match: {result}")

from collections import Counter

def most_frequent_word(strings_list: list[str]) -> str | None:
    """
    Find the word with the most occurrences in a list of strings.

    Parameters:
    strings_list (list[str]): A list of strings to analyze.

    Returns:
    str | None: The most frequent word, or None if the list is empty.
    """
    # Handle edge case: empty list
    if not strings_list:
        return None

    # Combine all strings into a single string and split into words
    all_words = " ".join(strings_list).split()

    # Use Counter to count occurrences of each word
    word_counts = Counter(all_words)

    # Find the word with the highest count
    most_common_word = word_counts.most_common(1)[0][0]

    return most_common_word

# Example usage
if __name__ == "__main__":
    test_cases = [
        ["hello world", "world is beautiful", "hello everyone"],  # Normal case
        ["apple banana", "banana orange", "apple mango"],         # Multiple frequent words
        [],                                                       # Empty list
        ["single"],                                               # Single word
        ["repeat repeat repeat", "repeat repeat"],                # Repeated word
        ["", " ", "  "]                                           # Edge case with empty strings
    ]

    for test in test_cases:
        result = most_frequent_word(test)
        print(f"Input: {test}")
        print(f"Most frequent word: {result}")
        print("---")


if __name__ == "__main__":
    pass
