import json
import os
from sklearn.preprocessing import StandardScaler
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from collections import Counter
from sklearn.model_selection import train_test_split
import random
from sklearn.neighbors import KNeighborsClassifier


def to_uppercase(input_string: str) -> str:
    """
    Convert the given string to uppercase.

    Parameters:
    input_string (str): The string to be converted to uppercase.

    Returns:
    str: The uppercase version of the input string. If the input is not a string, returns None.
    """
    # Check if the input is a string
    if not isinstance(input_string, str):
        print("Error: Input must be a string.")
        return None

    # Use the built-in upper() method to convert the string to uppercase
    return input_string.upper()

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        "hello world",  # Normal case
        "Python is Fun",  # Mixed case
        "12345",  # Numeric string
        "",  # Empty string
        123,  # Non-string input
        ["This", "is", "a", "list"],  # Non-string input
    ]

    for test in test_cases:
        result = to_uppercase(test)
        print(f"Input: {test}")
        print(f"Output: {result}")
        print("---")

def is_subarray(arr, subarr):
    """
    Check if `subarr` is a subarray of `arr`.

    Parameters:
    arr (list): The main array to search within.
    subarr (list): The subarray to check for.

    Returns:
    bool: True if `subarr` is a subarray of `arr`, False otherwise.
    """
    # Edge case: If the subarray is empty, it is always a subarray
    if not subarr:
        return True

    # Edge case: If the main array is empty but the subarray is not, it cannot be a subarray
    if not arr:
        return False

    # Edge case: If the subarray is longer than the main array, it cannot be a subarray
    if len(subarr) > len(arr):
        return False

    # Iterate through the main array to check for the subarray
    for i in range(len(arr) - len(subarr) + 1):
        # Check if the current slice of `arr` matches `subarr`
        if arr[i:i + len(subarr)] == subarr:
            return True

    # If no match is found, return False
    return False


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 2, 3, 4, 5], [2, 3]),  # True, subarray exists
        ([1, 2, 3, 4, 5], [3, 5]),  # False, not a contiguous subarray
        ([1, 2, 3, 4, 5], []),      # True, empty subarray
        ([], [1, 2]),               # False, main array is empty
        ([1, 2, 3], [1, 2, 3, 4]),  # False, subarray is longer
        ([5, 6, 7, 8], [6, 7]),     # True, subarray exists
        ([1, 1, 1, 1], [1, 1]),     # True, subarray exists
    ]

    # Run tests
    for arr, subarr in test_cases:
        result = is_subarray(arr, subarr)
        print(f"Is {subarr} a subarray of {arr}? {result}")

def is_hexadecimal_even_or_odd(hex_str):
    """
    Check whether the given hexadecimal number is even or odd.
    
    Parameters:
    hex_str (str): The hexadecimal number as a string.
    
    Returns:
    str: A message indicating whether the hexadecimal number is even or odd.
    """
    
    # Define the set of characters that represent even numbers in hexadecimal
    even_digits = {'0', '2', '4', '6', '8', 'A', 'C', 'E'}
    
    # Validate the input to ensure it is a valid hexadecimal number
    hex_str = hex_str.strip()  # Remove any leading/trailing whitespace
    if not hex_str:  # Check for empty string
        return "Invalid input: The string is empty."
    
    # Check if all characters are valid hexadecimal digits
    valid_hex_characters = set("0123456789ABCDEFabcdef")
    if any(char not in valid_hex_characters for char in hex_str):
        return "Invalid input: The string contains non-hexadecimal characters."
    
    # Convert the last character to uppercase to make the check case-insensitive
    last_char = hex_str[-1].upper()
    
    # Determine if the last character is even or odd
    if last_char in even_digits:
        return f"The hexadecimal number {hex_str} is even."
    else:
        return f"The hexadecimal number {hex_str} is odd."


def main():
    # Test cases to demonstrate the function
    test_cases = ["1A", "1B", "2C", "3D", "4E", "5F", "10", "0", "A", "F", "G", " "]
    for hex_num in test_cases:
        result = is_hexadecimal_even_or_odd(hex_num)
        print(result)


if __name__ == "__main__":
    main()

import math

def largest_triangle_in_ellipse(a: float, b: float) -> tuple:
    """
    Find the largest triangle that can be inscribed in an ellipse.

    Parameters:
    a (float): Semi-major axis of the ellipse.
    b (float): Semi-minor axis of the ellipse.

    Returns:
    tuple: A tuple containing:
        - Coordinates of the three vertices of the triangle.
        - Area of the triangle.
    """
    # Step 1: Calculate the angles for the vertices (120 degrees apart)
    theta = 0  # Starting angle (can be any angle due to symmetry)
    angles = [theta, theta + 2 * math.pi / 3, theta + 4 * math.pi / 3]

    # Step 2: Calculate the coordinates of the vertices using parametric equations
    vertices = [(a * math.cos(angle), b * math.sin(angle)) for angle in angles]

    # Step 3: Calculate the area of the triangle
    (x1, y1), (x2, y2), (x3, y3) = vertices
    area = 0.5 * abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))

    return vertices, area

# Example usage
if __name__ == "__main__":
    a = 5  # Semi-major axis
    b = 3  # Semi-minor axis

    vertices, area = largest_triangle_in_ellipse(a, b)
    print("Vertices of the largest triangle:")
    for vertex in vertices:
        print(vertex)
    print(f"Area of the triangle: {area}")


if __name__ == "__main__":
    pass
