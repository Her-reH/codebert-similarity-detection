from sklearn.model_selection import train_test_split
from collections import Counter
from sklearn.ensemble import RandomForestClassifier
import os
import pandas as pd
import math
from sklearn.pipeline import Pipeline
import sys


def rearrange_alternating(arr: list) -> list:
    """
    Rearrange the array such that positive and negative numbers alternate.

    Parameters:
    arr (list): A list of integers.

    Returns:
    list: A rearranged list with alternating positive and negative numbers.
          If there are more positive or negative numbers, they are placed at the end.
    """
    # Separate positive and negative numbers
    positives = [num for num in arr if num > 0]
    negatives = [num for num in arr if num < 0]

    # Initialize pointers for the result array
    result = []
    pos_ptr = neg_ptr = 0

    # Alternate between positive and negative numbers
    while pos_ptr < len(positives) and neg_ptr < len(negatives):
        result.append(positives[pos_ptr])
        result.append(negatives[neg_ptr])
        pos_ptr += 1
        neg_ptr += 1

    # Append remaining positive numbers (if any)
    while pos_ptr < len(positives):
        result.append(positives[pos_ptr])
        pos_ptr += 1

    # Append remaining negative numbers (if any)
    while neg_ptr < len(negatives):
        result.append(negatives[neg_ptr])
        neg_ptr += 1

    return result


# Example usage
if __name__ == "__main__":
    test_cases = [
        [1, -3, 5, -6, -2, 4],  # Normal case
        [-1, -2, -3, 4, 5],     # More negatives
        [1, 2, 3, -4],          # More positives
        [1, -1],                # Equal positives and negatives
        [],                     # Empty array
        [1],                    # Single positive
        [-1],                   # Single negative
        [1, 2, 3, 4, 5],        # All positives
        [-1, -2, -3, -4, -5]    # All negatives
    ]

    for test in test_cases:
        result = rearrange_alternating(test)
        print(f"Input: {test}")
        print(f"Rearranged: {result}")
        print("---")

def remove_nested_records(input_tuple):
    """
    Recursively removes nested records (tuples and lists) from the given input tuple.
    
    Parameters:
        input_tuple (tuple): The tuple from which nested records are to be removed.
    
    Returns:
        tuple: A new tuple containing only the non-nested elements.
    """
    result = []  # List to collect non-nested elements

    # Iterate through each element in the input tuple
    for item in input_tuple:
        # Check if the item is a tuple or a list
        if isinstance(item, (tuple, list)):
            # If it is a nested structure, we process it recursively
            flattened = remove_nested_records(item)
            result.extend(flattened)  # Add the flattened items to the result
        else:
            # If it is not a nested structure, we add it directly to the result
            result.append(item)

    return tuple(result)  # Convert the result list back to a tuple


def main():
    # Example input tuple with nested records
    example_tuple = (1, 2, (3, 4), [5, 6, (7, 8)], 9)
    
    # Call the function and store the result
    cleaned_tuple = remove_nested_records(example_tuple)
    
    # Print the original and cleaned tuples
    print("Original Tuple:", example_tuple)
    print("Cleaned Tuple:", cleaned_tuple)

    
if __name__ == "__main__":
    main()

import math

def area_of_sector(radius, angle):
    """
    Calculate the area of a sector of a circle.

    Parameters:
    radius (float): The radius of the circle.
    angle (float): The central angle of the sector in degrees.

    Returns:
    float: The area of the sector, or None if inputs are invalid.
    """

    # Validate inputs
    if radius < 0:
        print("Error: Radius cannot be negative.")
        return None
    if angle < 0 or angle > 360:
        print("Error: Angle must be between 0 and 360 degrees.")
        return None

    # Calculate the area of the sector
    area = (angle / 360) * math.pi * (radius ** 2)
    return area

def main():
    # Example usage
    radius = 5
    angle = 90
    sector_area = area_of_sector(radius, angle)

    if sector_area is not None:
        print(f"The area of the sector with radius {radius} and angle {angle}° is: {sector_area:.2f}")

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
