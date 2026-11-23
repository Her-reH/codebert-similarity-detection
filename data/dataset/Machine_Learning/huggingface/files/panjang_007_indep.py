import math
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
from sklearn.linear_model import LogisticRegression
import json
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from collections import Counter
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np


def is_demlo_number(num):
    """
    Check if the given number is a demlo number.
    
    A demlo number is defined as a number where the 
    sum of its digits is equal to the product of its digits.
    
    :param num: Integer input number to check
    :return: True if num is a demlo number, False otherwise
    """
    # Convert the number to a string to easily iterate over digits
    digits = str(num)
    
    # Initialize sum and product
    digit_sum = 0
    digit_product = 1  # Start with 1 because we'll be multiplying
    
    # Iterate through each digit in the number
    for digit in digits:
        digit_value = int(digit)  # Convert character back to integer
        digit_sum += digit_value   # Add to sum
        digit_product *= digit_value  # Multiply to product
    
    # Check if the sum is equal to the product
    return digit_sum == digit_product


def main():
    # Example usage
    number_to_check = 123  # Change this number to test different cases
    if is_demlo_number(number_to_check):
        print(f"{number_to_check} is a demlo number.")
    else:
        print(f"{number_to_check} is not a demlo number.")


# Entry point of the program
if __name__ == "__main__":
    main()

def sum_of_arithmetic_progression(first_term: int, common_difference: int, num_terms: int) -> float:
    """
    Calculate the sum of an arithmetic progression (AP).

    The sum of an AP is given by the formula:
    S_n = n/2 * [2a + (n - 1)d]
    where:
    - S_n is the sum of the first n terms,
    - a is the first term,
    - d is the common difference,
    - n is the number of terms.

    Parameters:
    first_term (int): The first term of the AP.
    common_difference (int): The common difference between terms.
    num_terms (int): The number of terms in the AP.

    Returns:
    float: The sum of the arithmetic progression.
    """
    # Handle edge cases: invalid number of terms
    if num_terms <= 0:
        raise ValueError("Number of terms must be a positive integer.")

    # Calculate the sum using the AP formula
    sum_ap = (num_terms / 2) * (2 * first_term + (num_terms - 1) * common_difference)
    return sum_ap

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (1, 1, 5),  # AP: 1, 2, 3, 4, 5 → Sum = 15
        (2, 3, 4),  # AP: 2, 5, 8, 11 → Sum = 26
        (10, -2, 6), # AP: 10, 8, 6, 4, 2, 0 → Sum = 30
        (5, 0, 3),  # AP: 5, 5, 5 → Sum = 15
        (0, 5, 10), # AP: 0, 5, 10, ..., 45 → Sum = 225
    ]

    for first_term, common_difference, num_terms in test_cases:
        try:
            result = sum_of_arithmetic_progression(first_term, common_difference, num_terms)
            print(f"AP: First term = {first_term}, Common difference = {common_difference}, Number of terms = {num_terms}")
            print(f"Sum of AP: {result}")
            print("---")
        except ValueError as e:
            print(f"Error: {e}")

def count_substrings_with_equal_sum_and_length(s):
    """
    Count the number of substrings where the sum of digits equals their length.
    
    :param s: A string consisting of digits (0-9).
    :return: The count of valid substrings.
    """
    count = 0  # Initialize count of valid substrings
    n = len(s)  # Length of the input string
    
    # Loop through each possible starting index of the substring
    for start in range(n):
        digit_sum = 0  # Reset digit sum for each new starting index
        
        # Loop through the end index of the substring
        for end in range(start, n):
            # Convert the character to an integer and add to digit_sum
            digit_sum += int(s[end])
            
            # Calculate the length of the current substring
            length = end - start + 1
            
            # Check if the sum of the digits equals the length of the substring
            if digit_sum == length:
                count += 1  # Increment count if condition is met
                
    return count  # Return the final count

def main():
    # Example usage
    input_string = "12345"
    result = count_substrings_with_equal_sum_and_length(input_string)
    print(f"Number of valid substrings in '{input_string}': {result}")

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
