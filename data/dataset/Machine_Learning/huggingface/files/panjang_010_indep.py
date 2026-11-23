from pathlib import Path
from sklearn.preprocessing import StandardScaler
import joblib
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
import sys
import math
import os
from sklearn.ensemble import RandomForestClassifier
import random
import json


def nth_decagonal_number(n):
    """
    Calculate the nth decagonal number using the formula:
    D(n) = n * (4n - 3)

    Parameters:
    n (int): The position of the decagonal number to find (1-based index)

    Returns:
    int: The nth decagonal number or None if n is not a valid positive integer
    """
    
    # Check if n is a valid positive integer
    if n <= 0:
        print("Error: n must be a positive integer.")
        return None
    
    # Calculate the nth decagonal number using the formula
    decagonal_number = n * (4 * n - 3)
    
    return decagonal_number

def main():
    # Example usage of the function
    n = 5  # Find the 5th decagonal number
    result = nth_decagonal_number(n)
    
    if result is not None:
        print(f"The {n}th decagonal number is: {result}")

if __name__ == "__main__":
    main()

def is_product_of_two_squares(n):
    """
    Check if the given number n can be represented as a product of two squares.

    Args:
    n (int): The number to check.

    Returns:
    bool: True if n can be expressed as the product of two squares, False otherwise.
    """
    # Special case for zero
    if n == 0:
        return True  # 0 can be represented as 0*0

    # If n is negative, it cannot be expressed as a product of two squares
    if n < 0:
        return False

    # Function to count the exponents of each prime factor
    def count_prime_factors(n):
        factors = {}
        # Check for number of 2s that divide n
        while n % 2 == 0:
            factors[2] = factors.get(2, 0) + 1
            n //= 2
        
        # n must be odd at this point, so we can skip even numbers
        for i in range(3, int(n**0.5) + 1, 2):
            while n % i == 0:
                factors[i] = factors.get(i, 0) + 1
                n //= i
        
        # This condition is to check if n is a prime number greater than 2
        if n > 2:
            factors[n] = factors.get(n, 0) + 1
        
        return factors

    # Get prime factors and their counts
    prime_factors = count_prime_factors(n)

    # Check the condition for the primes of the form 4k + 3
    for prime, exponent in prime_factors.items():
        if prime % 4 == 3 and exponent % 2 != 0:
            return False  # If a prime of the form 4k + 3 has an odd exponent, return False
    
    return True  # If all conditions are satisfied, return True

# Example usage
if __name__ == "__main__":
    number = 13  # Example number
    result = is_product_of_two_squares(number)
    print(f"{number} can be expressed as a product of two squares: {result}")

def find_max_indices(arr: list) -> list:
    """
    Find all index positions of the maximum values in a given list.

    Parameters:
    arr (list): A list of comparable elements (e.g., integers, floats).

    Returns:
    list: A list of indices where the maximum value occurs.
    """
    # Handle edge case: empty list
    if not arr:
        return []

    # Find the maximum value in the list
    max_value = max(arr)

    # Find all indices where the maximum value occurs
    max_indices = [index for index, value in enumerate(arr) if value == max_value]

    return max_indices

# Example usage
if __name__ == "__main__":
    test_cases = [
        [3, 1, 5, 7, 4, 7],  # Multiple maximum values
        [1, 1, 1],           # All elements are the same
        [],                  # Empty list
        [42],                # Single element
        [2, 3, 3, 4],        # Duplicates present
        [5, 5, 5, 5]         # All elements are maximum
    ]

    for test in test_cases:
        result = find_max_indices(test)
        print(f"Input: {test}")
        print(f"Indices of maximum values: {result}")
        print("---")

def group_by_second_element(tuples_list):
    """
    Groups the first elements of tuples based on the second elements.

    Parameters:
    tuples_list (list of tuples): A list of tuples where the first element is the value to group,
                                  and the second element is the key.

    Returns:
    dict: A dictionary where keys are the second elements of the tuples,
          and values are lists of the first elements grouped by the keys.
    """
    # Initialize an empty dictionary to store the grouped results
    grouped_dict = {}

    # Iterate through each tuple in the list
    for item in tuples_list:
        # Extract the key (second element) and value (first element)
        key = item[1]
        value = item[0]

        # Check if the key already exists in the dictionary
        if key in grouped_dict:
            # If it exists, append the value to the corresponding list
            grouped_dict[key].append(value)
        else:
            # If it doesn't exist, create a new key with the value in a list
            grouped_dict[key] = [value]

    return grouped_dict


# Example usage
if __name__ == "__main__":
    # Test case 1: Normal input
    input_list = [(1, 'a'), (2, 'b'), (3, 'a'), (4, 'c'), (5, 'b')]
    result = group_by_second_element(input_list)
    print("Test Case 1:", result)  # Output: {'a': [1, 3], 'b': [2, 5], 'c': [4]}

    # Test case 2: Empty input
    empty_list = []
    result = group_by_second_element(empty_list)
    print("Test Case 2:", result)  # Output: {}

    # Test case 3: Single-element tuples
    single_list = [(10, 'x')]
    result = group_by_second_element(single_list)
    print("Test Case 3:", result)  # Output: {'x': [10]}

    # Test case 4: Duplicate keys
    duplicate_list = [(1, 'a'), (2, 'a'), (3, 'a')]
    result = group_by_second_element(duplicate_list)
    print("Test Case 4:", result)  # Output: {'a': [1, 2, 3]}


if __name__ == "__main__":
    pass
