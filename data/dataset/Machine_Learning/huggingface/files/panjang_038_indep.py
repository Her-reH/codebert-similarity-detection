import math
import pandas as pd
from pathlib import Path
import json
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import joblib
import sys
from collections import Counter
import os
import numpy as np


def lateral_surface_area_cuboid(length: float, width: float, height: float) -> float:
    """
    Calculate the lateral surface area of a cuboid.

    The lateral surface area of a cuboid is the area of the four vertical faces,
    excluding the top and bottom faces. It is calculated as:
    Lateral Surface Area = 2 * height * (length + width)

    Parameters:
    length (float): The length of the cuboid.
    width (float): The width of the cuboid.
    height (float): The height of the cuboid.

    Returns:
    float: The lateral surface area of the cuboid.

    Raises:
    ValueError: If any of the dimensions are non-positive.
    """
    # Validate input dimensions
    if length <= 0 or width <= 0 or height <= 0:
        raise ValueError("All dimensions must be positive numbers.")

    # Calculate lateral surface area
    lateral_area = 2 * height * (length + width)
    return lateral_area

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (5, 3, 4),  # Normal case
        (2, 2, 2),  # Cube (special case of cuboid)
        (1, 1, 1),  # Small cuboid
        (10, 5, 2), # Another normal case
        (0, 3, 4),  # Invalid case (zero length)
        (-2, 3, 4), # Invalid case (negative length)
    ]

    for dimensions in test_cases:
        try:
            length, width, height = dimensions
            result = lateral_surface_area_cuboid(length, width, height)
            print(f"Dimensions: {dimensions}")
            print(f"Lateral Surface Area: {result}")
        except ValueError as e:
            print(f"Dimensions: {dimensions}")
            print(f"Error: {e}")
        print("---")

def left_rotate_bits(number: int, rotations: int) -> int:
    """
    Left rotate the bits of a given number by a specified number of rotations.

    Parameters:
    number (int): The number whose bits are to be rotated.
    rotations (int): The number of bit rotations to perform.

    Returns:
    int: The result of the left bit rotation.
    """
    # Handle edge case: if rotations are 0, return the number as is
    if rotations == 0:
        return number

    # Determine the number of bits required to represent the number
    num_bits = number.bit_length()

    # Handle edge case: if the number is 0, return 0
    if num_bits == 0:
        return 0

    # Normalize rotations to avoid unnecessary full cycles
    rotations = rotations % num_bits

    # Perform the left rotation:
    # 1. Shift the number left by 'rotations' bits
    # 2. Combine with the bits that "wrap around" using bitwise OR
    return ((number << rotations) | (number >> (num_bits - rotations))) & ((1 << num_bits) - 1)

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (0b10110011, 2),  # Normal case
        (0b1, 5),         # Single bit, multiple rotations
        (0b0, 3),         # Zero case
        (0b11110000, 4),  # Full rotation
        (0b101010, 0)     # No rotation
    ]

    for number, rotations in test_cases:
        result = left_rotate_bits(number, rotations)
        print(f"Input: {bin(number)}, Rotations: {rotations}")
        print(f"Result: {bin(result)}")
        print("---")

def minimize_string_length(s):
    """
    This function minimizes the length of the string by removing all occurrences
    of only one character and returns the minimum length of the resulting string.
    
    :param s: The input string from which characters will be removed.
    :return: The minimum length of the string after removing one character.
    """
    # If the string is empty, return 0
    if not s:
        return 0

    # Initialize a dictionary to count occurrences of each character
    char_count = {}
    for char in s:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1

    # Initialize the minimum length to the original length of the string
    min_length = len(s)

    # Iterate over the unique characters to find the minimum length
    for char in char_count:
        # Calculate the new length after removing all occurrences of `char`
        new_length = len(s) - char_count[char]
        # Update min_length if new_length is smaller
        if new_length < min_length:
            min_length = new_length

    return min_length


def main():
    # Test cases
    test_strings = [
        "hello",    # Expected output: 4 (remove 'h' or 'o')
        "aaaaa",    # Expected output: 0 (remove 'a')
        "abcde",    # Expected output: 4 (remove any one character)
        "",         # Expected output: 0 (empty string)
        "aabbcc",   # Expected output: 4 (remove any one character)
    ]

    for s in test_strings:
        result = minimize_string_length(s)
        print(f"Minimized length of '{s}': {result}")

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
