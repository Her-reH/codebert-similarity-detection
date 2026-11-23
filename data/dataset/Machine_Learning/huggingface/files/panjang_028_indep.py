import matplotlib.pyplot as plt
import os
from sklearn.linear_model import LogisticRegression
import pandas as pd
import json
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
from sklearn.preprocessing import StandardScaler
import random


def run_length_encoding(input_list):
    # Check for an empty input list
    if not input_list:
        return []

    # Initialize the encoded result list and the count for the first element
    encoded_result = []
    current_element = input_list[0]
    count = 1

    # Iterate through the input list starting from the second element
    for i in range(1, len(input_list)):
        if input_list[i] == current_element:
            # If the current element is the same, increment the count
            count += 1
        else:
            # If the current element is different, append the current element and its count
            encoded_result.append((current_element, count))
            # Update current_element to the new element and reset the count
            current_element = input_list[i]
            count = 1

    # Append the last element and its count after exiting the loop
    encoded_result.append((current_element, count))

    return encoded_result


def main():
    # Example input
    input_list = ['A', 'A', 'B', 'B', 'B', 'C', 'C', 'C', 'C', 'D']
    # Get the run-length encoded result
    encoded_output = run_length_encoding(input_list)
    # Print the result
    print(encoded_output)


if __name__ == "__main__":
    main()

def extract_rear_elements(tuples_list):
    """
    Extracts the last element from each tuple in a list of tuples.

    Args:
        tuples_list (list of tuple): A list containing tuples from which to extract the last element.

    Returns:
        list: A list containing the last elements of each tuple.
    
    Raises:
        ValueError: If the input is not a list or if any tuple is empty.
    """
    
    # Check if the input is a list
    if not isinstance(tuples_list, list):
        raise ValueError("Input must be a list.")
    
    # Initialize an empty list to store the last elements
    last_elements = []
    
    # Loop through each tuple in the list
    for tup in tuples_list:
        # Check if the current item is a tuple
        if not isinstance(tup, tuple):
            raise ValueError("All items in the list must be tuples.")
        
        # Check if the tuple is not empty
        if len(tup) == 0:
            raise ValueError("Tuples must not be empty.")
        
        # Append the last element of the tuple to the list
        last_elements.append(tup[-1])
    
    return last_elements


def main():
    # Example list of tuples
    tuples_list = [(1, 2, 3), (4, 5, 6), (7, 8, 9)]
    
    # Extracting the last elements from the list of tuples
    result = extract_rear_elements(tuples_list)
    
    # Print the result
    print("Last elements extracted:", result)


if __name__ == "__main__":
    main()

def divide_tuples(tuple1, tuple2):
    """
    Perform element-wise division between two tuples.

    Parameters:
    tuple1 (tuple): The first tuple containing the numerators.
    tuple2 (tuple): The second tuple containing the denominators.

    Returns:
    tuple: A new tuple containing the results of the division.
           If an element in tuple2 is zero, the result for that position will be None.
    
    Raises:
    ValueError: If the tuples are of different lengths.
    """
    
    # Check if both tuples have the same length
    if len(tuple1) != len(tuple2):
        raise ValueError("Both tuples must be of the same length.")
    
    # Perform element-wise division and handle division by zero
    result = []
    for a, b in zip(tuple1, tuple2):
        if b == 0:
            # Handle division by zero
            result.append(None)  # or you could append float('inf')
        else:
            result.append(a / b)
    
    return tuple(result)


def main():
    # Test the function with example tuples
    tuple1 = (10, 20, 30)
    tuple2 = (2, 0, 5)

    try:
        result = divide_tuples(tuple1, tuple2)
        print("Result of division:", result)
    except ValueError as e:
        print("Error:", e)


if __name__ == "__main__":
    main()

def rhombus_area(diagonal1: float, diagonal2: float) -> float:
    """
    Calculate the area of a rhombus given its two diagonals.

    Parameters:
    diagonal1 (float): The length of the first diagonal.
    diagonal2 (float): The length of the second diagonal.

    Returns:
    float: The area of the rhombus.

    Raises:
    ValueError: If either diagonal is non-positive.
    """
    # Validate inputs: diagonals must be positive numbers
    if diagonal1 <= 0 or diagonal2 <= 0:
        raise ValueError("Diagonals must be positive numbers.")

    # Calculate the area using the formula: (d1 * d2) / 2
    area = (diagonal1 * diagonal2) / 2
    return area

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (10, 8),       # Normal case
        (5.5, 7.2),    # Decimal inputs
        (0, 5),        # Invalid case: zero diagonal
        (-3, 4),       # Invalid case: negative diagonal
        (12, 12),      # Equal diagonals (square-like rhombus)
    ]

    for d1, d2 in test_cases:
        try:
            area = rhombus_area(d1, d2)
            print(f"Diagonals: {d1}, {d2} -> Area: {area}")
        except ValueError as e:
            print(f"Diagonals: {d1}, {d2} -> Error: {e}")


if __name__ == "__main__":
    pass
