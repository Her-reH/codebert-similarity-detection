from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
import sys
import joblib
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import math
import json
import numpy as np


def min_swaps_to_convert(s1: str, s2: str) -> int:
    """
    Count the minimum number of swaps required to convert binary string s1 to s2.

    Parameters:
    s1 (str): The source binary string.
    s2 (str): The target binary string.

    Returns:
    int: The minimum number of swaps required, or -1 if conversion is not possible.
    """
    # Check if the lengths of the strings are the same
    if len(s1) != len(s2):
        return -1

    # Check if the number of 1s and 0s in both strings are the same
    if s1.count('1') != s2.count('1') or s1.count('0') != s2.count('0'):
        return -1

    # Initialize the swap count
    swaps = 0

    # Iterate through the strings
    for i in range(len(s1)):
        # If the characters at the current position are different
        if s1[i] != s2[i]:
            # Find the index where s1 and s2 match after the current position
            j = i + 1
            while j < len(s1) and s1[j] == s2[j]:
                j += 1

            # If no such index is found, conversion is not possible
            if j >= len(s1):
                return -1

            # Swap the characters in s1
            s1 = s1[:i] + s1[j] + s1[i+1:j] + s1[i] + s1[j+1:]
            swaps += 1

    return swaps

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ("1100", "1001"),  # Expected: 1
        ("1010", "0101"),  # Expected: 2
        ("1111", "0000"),  # Expected: -1 (not possible)
        ("1001", "1001"),  # Expected: 0 (no swaps needed)
        ("101010", "010101"),  # Expected: 3
        ("110011", "001111"),  # Expected: -1 (not possible)
    ]

    for s1, s2 in test_cases:
        result = min_swaps_to_convert(s1, s2)
        print(f"Input: s1 = {s1}, s2 = {s2}")
        print(f"Minimum swaps required: {result}")
        print("---")

def max_aggregate(tuples_list):
    """
    Calculate the maximum aggregate from a list of tuples.

    :param tuples_list: List of tuples containing numeric values
    :return: The maximum aggregate (sum of elements) found in the tuples
    """
    # Check if the input list is empty
    if not tuples_list:
        return None  # Return None if there are no tuples
    
    # Initialize the maximum aggregate variable
    max_sum = float('-inf')  # Start with the lowest possible value

    # Iterate over each tuple in the list
    for tup in tuples_list:
        # Calculate the sum of the current tuple
        current_sum = sum(tup)
        
        # Update the maximum sum if the current sum is greater
        if current_sum > max_sum:
            max_sum = current_sum

    # Return the maximum aggregate found
    return max_sum

def main():
    # Example list of tuples
    data = [(1, 2, 3), (4, 5), (10, 20, 30), (1, 1, 1, 1)]
    
    # Calculate the maximum aggregate
    result = max_aggregate(data)
    
    # Print the result
    print(f"The maximum aggregate is: {result}")

if __name__ == "__main__":
    main()

def factorial(n):
    """Calculate the factorial of a number n."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def binomial_coefficient(n, k):
    """Calculate the binomial coefficient C(n, k).
    
    Args:
    n (int): Total number of items.
    k (int): Number of items to choose.
    
    Returns:
    int: The binomial coefficient C(n, k).
    
    Raises:
    ValueError: If k is greater than n or if n or k is negative.
    """
    if k < 0 or n < 0:
        raise ValueError("n and k must be non-negative integers.")
    if k > n:
        return 0  # C(n, k) is zero if k > n
    
    # Use the property C(n, k) = C(n, n-k) to minimize calculations
    k = min(k, n - k)
    
    # Calculate the binomial coefficient using a multiplicative approach
    result = 1
    for i in range(k):
        result = result * (n - i) // (i + 1)  # Use integer division
    return result

def main():
    # Example usage
    n = 5
    k = 2
    print(f"The binomial coefficient C({n}, {k}) is: {binomial_coefficient(n, k)}")

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
