import matplotlib.pyplot as plt
import joblib
import numpy as np
from collections import Counter
from sklearn.linear_model import LogisticRegression
import os
from sklearn.preprocessing import StandardScaler
import math
from sklearn.ensemble import RandomForestClassifier
import json


def zip_lists_of_lists(list1, list2):
    """
    Zips two given lists of lists into a single list of tuples.
    
    Parameters:
    list1 (list of list): The first list of lists.
    list2 (list of list): The second list of lists.
    
    Returns:
    list of tuple: A combined list of tuples from the input lists.
    """
    
    # Initialize an empty list to store the result
    zipped_result = []
    
    # Using zip to iterate over the inner lists of both lists
    for inner_list1, inner_list2 in zip(list1, list2):
        # Combine elements from both inner lists
        # Use zip to pair elements, and then flatten the tuples
        zipped_result.extend(zip(inner_list1, inner_list2))
    
    return zipped_result

def main():
    # Example input
    list1 = [[1, 2], [3, 4]]
    list2 = [['a', 'b'], ['c', 'd']]
    
    # Call the zip function and print the result
    result = zip_lists_of_lists(list1, list2)
    print(result)  # Output: [(1, 'a'), (2, 'b'), (3, 'c'), (4, 'd')]

if __name__ == "__main__":
    main()

def decimal_to_binary(decimal: int) -> str:
    """
    Convert a decimal number to its binary representation.

    Parameters:
    decimal (int): The decimal number to convert.

    Returns:
    str: The binary representation of the decimal number as a string.
    """
    # Handle edge case: if the input is 0, return "0"
    if decimal == 0:
        return "0"

    # Handle negative numbers by converting their absolute value
    is_negative = decimal < 0
    decimal = abs(decimal)

    binary_digits = []  # List to store binary digits

    # Convert decimal to binary using division by 2
    while decimal > 0:
        binary_digits.append(str(decimal % 2))  # Append the remainder
        decimal = decimal // 2  # Update decimal to the quotient

    # Reverse the list to get the correct binary representation
    binary_digits.reverse()

    # Join the list into a string
    binary_string = ''.join(binary_digits)

    # Add a negative sign if the original number was negative
    if is_negative:
        binary_string = '-' + binary_string

    return binary_string

# Example usage
if __name__ == "__main__":
    test_cases = [
        10,  # Positive number
        0,   # Zero
        -5,  # Negative number
        255, # Large positive number
        -128 # Large negative number
    ]

    for test in test_cases:
        result = decimal_to_binary(test)
        print(f"Decimal: {test} -> Binary: {result}")

def adjacent_element_concatenation(input_tuple):
    """
    This function takes a tuple of strings and concatenates each adjacent pair of elements.
    If the tuple has an odd number of elements, the last element will be concatenated by itself.
    
    Parameters:
        input_tuple (tuple): A tuple containing strings to be concatenated.
        
    Returns:
        tuple: A tuple containing the concatenated results.
    """
    # Ensure the input is a tuple
    if not isinstance(input_tuple, tuple):
        raise ValueError("Input must be a tuple")

    # Initialize an empty list to hold concatenated results
    concatenated_list = []

    # Iterate through the tuple, stepping by 2 to access adjacent pairs
    for i in range(0, len(input_tuple), 2):
        # Concatenate the current element with the next one if it exists
        if i + 1 < len(input_tuple):
            concatenated_list.append(input_tuple[i] + input_tuple[i + 1])
        else:
            # If it's the last element with no adjacent, append it as is
            concatenated_list.append(input_tuple[i])

    # Convert the list back to a tuple and return
    return tuple(concatenated_list)

def main():
    # Example input tuple
    input_data = ("Hello", "World", "Python", "is", "great")
    
    # Perform adjacent element concatenation
    result = adjacent_element_concatenation(input_data)
    
    # Print the result
    print("Original Tuple:", input_data)
    print("Concatenated Tuple:", result)

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
