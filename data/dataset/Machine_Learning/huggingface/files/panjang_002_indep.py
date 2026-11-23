import os
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from collections import Counter
import sys
import random
import json
from sklearn.model_selection import train_test_split


def chunk_tuple(t: tuple, n: int) -> tuple:
    """
    Split a tuple into smaller tuples (chunks) of size n.

    Parameters:
    t (tuple): The input tuple to be chunked.
    n (int): The size of each chunk.

    Returns:
    tuple: A tuple of tuples, where each inner tuple is a chunk of size n.
           If the tuple cannot be evenly divided, the last chunk will contain the remaining elements.
    """
    # Handle edge cases
    if not t:  # Empty tuple
        return ()
    if n <= 0:  # Invalid chunk size
        raise ValueError("Chunk size must be a positive integer.")

    # Use list comprehension to create chunks
    chunks = tuple(t[i:i + n] for i in range(0, len(t), n))
    return chunks


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ((1, 2, 3, 4, 5, 6, 7), 3),  # Normal case
        ((1, 2, 3, 4, 5), 2),        # Uneven division
        ((), 2),                     # Empty tuple
        ((1, 2, 3), 5),              # Chunk size larger than tuple
        ((1, 2, 3, 4), 1),           # Chunk size of 1
        ((1, 2, 3, 4), 4)            # Chunk size equal to tuple length
    ]

    for t, n in test_cases:
        try:
            result = chunk_tuple(t, n)
            print(f"Input: {t}, Chunk size: {n}")
            print(f"Result: {result}")
            print("---")
        except ValueError as e:
            print(f"Error: {e}")

def count_integral_coordinates(x, y, s):
    """
    Count the number of integral coordinates that lie strictly inside a square.

    Parameters:
    x (int): The x-coordinate of the bottom-left corner of the square.
    y (int): The y-coordinate of the bottom-left corner of the square.
    s (int): The side length of the square.

    Returns:
    int: The number of integral coordinates inside the square.
    """
    # If the side length is less than or equal to 1, there are no integral coordinates inside
    if s <= 1:
        return 0
    
    # Calculate the number of integral coordinates along one dimension
    integral_count_per_dimension = s - 1
    
    # Total integral coordinates inside the square is the product of counts along both dimensions
    total_integral_coordinates = integral_count_per_dimension * integral_count_per_dimension
    
    return total_integral_coordinates


def main():
    # Example usage
    x = 0  # x-coordinate of the bottom-left corner
    y = 0  # y-coordinate of the bottom-left corner
    s = 5  # Side length of the square
    
    result = count_integral_coordinates(x, y, s)
    print(f"The number of integral coordinates inside the square is: {result}")

if __name__ == "__main__":
    main()

def flatten_tuple_list_to_string(tuple_list):
    """
    Flatten a list of tuples into a single string.

    Parameters:
    tuple_list (list of tuples): A list containing tuples to be flattened.

    Returns:
    str: A single string formed by concatenating all elements from the tuples.
    """
    # Handle edge case: if the input is empty or not a list
    if not isinstance(tuple_list, list) or not tuple_list:
        return ""

    # Use a list comprehension to extract all elements from the tuples
    flattened_elements = [str(item) for tup in tuple_list for item in tup]

    # Join the elements into a single string with no separator
    result = "".join(flattened_elements)

    return result


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [("a", "b"), ("c", "d")],  # Normal case
        [("1", "2", "3"), ("4", "5")],  # Tuples with numbers
        [],  # Empty list
        [("single",)],  # Single tuple with one element
        [("hello",), ("world",)],  # Tuples with single elements
        [("a", "b"), (), ("c", "d")],  # Tuple with an empty tuple
    ]

    for test in test_cases:
        print(f"Input: {test}")
        print(f"Output: {flatten_tuple_list_to_string(test)}")
        print("---")


if __name__ == "__main__":
    pass
