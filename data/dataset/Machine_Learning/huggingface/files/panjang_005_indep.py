import numpy as np
import json
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
from sklearn.pipeline import Pipeline
import sys
import os


def find_minimum(num1: int | float, num2: int | float) -> int | float:
    """
    Find the minimum of two numbers.

    Parameters:
    num1 (int | float): The first number.
    num2 (int | float): The second number.

    Returns:
    int | float: The smaller of the two numbers.
    """
    # Compare the two numbers and return the smaller one
    return num1 if num1 < num2 else num2

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        (3, 5),          # Positive integers
        (-1, -5),        # Negative integers
        (0, 0),          # Both numbers are the same
        (3.5, 2.7),      # Floating-point numbers
        (-3.2, 1.8),     # One negative, one positive
        (0, -10),        # Zero and a negative number
    ]

    for num1, num2 in test_cases:
        result = find_minimum(num1, num2)
        print(f"Minimum of {num1} and {num2} is: {result}")

def sort_tuples_alphabetically(tuples_list: list[tuple]) -> list[tuple]:
    """
    Sorts a list of tuples alphabetically by the first item of each tuple.

    Parameters:
    tuples_list (list[tuple]): A list of tuples to be sorted.

    Returns:
    list[tuple]: The sorted list of tuples.
    """
    # Use the sorted() function with a custom key to sort by the first element of each tuple
    sorted_list = sorted(tuples_list, key=lambda x: x[0])
    return sorted_list

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [("banana", 3), ("apple", 2), ("cherry", 5)],  # Normal case
        [("zebra", 1), ("apple", 2), ("banana", 3)],   # Already sorted
        [("apple", 1)],                                # Single tuple
        [],                                            # Empty list
        [("apple", 1), ("apple", 2)],                  # Duplicate first elements
    ]

    for test in test_cases:
        print(f"Input: {test}")
        result = sort_tuples_alphabetically(test)
        print(f"Sorted: {result}")
        print("---")

import re
from typing import Optional, Tuple

def extract_date_from_url(url: str) -> Optional[Tuple[int, int, int]]:
    """
    Extracts the year, month, and date from a URL using regex.

    Parameters:
    url (str): The URL containing the date in the format YYYY/MM/DD or YYYY-MM-DD.

    Returns:
    Optional[Tuple[int, int, int]]: A tuple containing (year, month, date) if found, otherwise None.
    """
    # Define the regex pattern to match dates in the format YYYY/MM/DD or YYYY-MM-DD
    date_pattern = re.compile(r"(\d{4})[/-](\d{2})[/-](\d{2})")

    # Search for the pattern in the URL
    match = date_pattern.search(url)

    if match:
        # Extract year, month, and date from the matched groups
        year = int(match.group(1))
        month = int(match.group(2))
        day = int(match.group(3))

        # Validate the extracted values (e.g., month should be between 1 and 12)
        if 1 <= month <= 12 and 1 <= day <= 31:
            return year, month, day

    # Return None if no valid date is found
    return None

# Example usage
if __name__ == "__main__":
    test_urls = [
        "https://example.com/news/2023/10/05/some-article",
        "https://example.com/blog/2022-12-25/holiday-post",
        "https://example.com/2021/02/30/invalid-date",  # Invalid date
        "https://example.com/no-date-here",            # No date in URL
        "https://example.com/2020/13/01/invalid-month" # Invalid month
    ]

    for url in test_urls:
        result = extract_date_from_url(url)
        print(f"URL: {url}")
        print(f"Extracted Date: {result}")
        print("---")


if __name__ == "__main__":
    pass
