import matplotlib.pyplot as plt
import os
from sklearn.linear_model import LogisticRegression
import pandas as pd
from collections import Counter
from sklearn.pipeline import Pipeline
import json
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
import sys
from sklearn.model_selection import train_test_split


def sum_of_digits(base, power):
    """
    Calculate the sum of all digits of the number base raised to the specified power.

    Parameters:
    base (int): The base number.
    power (int): The power to which the base is raised.

    Returns:
    int: The sum of the digits of the result.
    """
    # Edge case: if base is 0 and power is 0, return 1 (0^0 is conventionally 1)
    if base == 0 and power == 0:
        return 1
    
    # Calculate the result of base raised to the power
    result = base ** power
    
    # Convert the result to a string to iterate over each digit
    result_str = str(result)
    
    # Calculate the sum of the digits
    digit_sum = sum(int(digit) for digit in result_str)
    
    return digit_sum

def main():
    # Example usage:
    base = 2
    power = 15
    print(f"The sum of digits of {base}^{power} is: {sum_of_digits(base, power)}")

if __name__ == "__main__":
    main()

def toggle_case(input_string: str) -> str:
    """
    Toggles the case of each character in the input string.

    Parameters:
    input_string (str): The string whose characters' case needs to be toggled.

    Returns:
    str: The string with toggled case characters.
    """
    # Initialize an empty string to store the result
    toggled_string = ""

    # Iterate through each character in the input string
    for char in input_string:
        # Check if the character is lowercase
        if char.islower():
            # Convert it to uppercase and add to the result
            toggled_string += char.upper()
        # Check if the character is uppercase
        elif char.isupper():
            # Convert it to lowercase and add to the result
            toggled_string += char.lower()
        else:
            # If it's not a letter (e.g., numbers, symbols), add it as is
            toggled_string += char

    return toggled_string


# Test cases to verify the function
if __name__ == "__main__":
    # Test case 1: Mixed case string
    test1 = "Hello World!"
    print(f"Input: {test1}")
    print(f"Output: {toggle_case(test1)}")
    print("---")

    # Test case 2: All lowercase
    test2 = "python"
    print(f"Input: {test2}")
    print(f"Output: {toggle_case(test2)}")
    print("---")

    # Test case 3: All uppercase
    test3 = "PROGRAMMING"
    print(f"Input: {test3}")
    print(f"Output: {toggle_case(test3)}")
    print("---")

    # Test case 4: String with numbers and symbols
    test4 = "123!@#AbC"
    print(f"Input: {test4}")
    print(f"Output: {toggle_case(test4)}")
    print("---")

    # Test case 5: Empty string
    test5 = ""
    print(f"Input: {test5}")
    print(f"Output: {toggle_case(test5)}")
    print("---")

def is_palindrome(n: int) -> bool:
    """
    Check if a number is a palindrome.

    Parameters:
    n (int): The number to check.

    Returns:
    bool: True if the number is a palindrome, False otherwise.
    """
    return str(n) == str(n)[::-1]


def next_smallest_palindrome(n: int) -> int:
    """
    Find the next smallest palindrome greater than the given number.

    Parameters:
    n (int): The number to find the next palindrome for.

    Returns:
    int: The next smallest palindrome.
    """
    # Start checking from the next number
    n += 1

    # Loop until we find a palindrome
    while True:
        if is_palindrome(n):
            return n
        n += 1


# Test cases
if __name__ == "__main__":
    test_cases = [
        123,        # Normal case
        121,        # Already a palindrome
        999,        # Edge case: all digits are 9
        1,          # Single-digit number
        1001,       # Palindrome with even digits
        12321,      # Palindrome with odd digits
        0           # Edge case: zero
    ]

    for num in test_cases:
        result = next_smallest_palindrome(num)
        print(f"Input: {num}, Next smallest palindrome: {result}")

import math

def is_valid_triangle(p1: tuple, p2: tuple, p3: tuple) -> bool:
    """
    Check if three points form a valid triangle.

    A triangle is valid if the sum of the lengths of any two sides is greater than the length of the third side.

    Parameters:
    p1 (tuple): Coordinates of the first point (x1, y1).
    p2 (tuple): Coordinates of the second point (x2, y2).
    p3 (tuple): Coordinates of the third point (x3, y3).

    Returns:
    bool: True if the points form a valid triangle, False otherwise.
    """
    # Calculate the distances between the points (sides of the triangle)
    def distance(a: tuple, b: tuple) -> float:
        """Calculate the Euclidean distance between two points."""
        return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)

    # Compute the lengths of the sides
    side1 = distance(p1, p2)
    side2 = distance(p2, p3)
    side3 = distance(p1, p3)

    # Check the triangle inequality theorem
    if (side1 + side2 > side3) and (side2 + side3 > side1) and (side1 + side3 > side2):
        return True
    else:
        return False

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ((0, 0), (1, 0), (0, 1)),  # Valid triangle
        ((0, 0), (0, 0), (0, 0)),  # All points are the same (invalid)
        ((0, 0), (1, 0), (2, 0)),  # Collinear points (invalid)
        ((0, 0), (1, 1), (2, 2)),  # Collinear points (invalid)
        ((0, 0), (3, 0), (1.5, 2.598))  # Valid triangle (equilateral)
    ]

    for points in test_cases:
        p1, p2, p3 = points
        result = is_valid_triangle(p1, p2, p3)
        print(f"Points: {p1}, {p2}, {p3}")
        print(f"Is valid triangle? {result}")
        print("---")


if __name__ == "__main__":
    pass
