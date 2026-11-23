from pathlib import Path
import joblib
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import numpy as np
import random
from sklearn.model_selection import train_test_split
from collections import Counter
from sklearn.linear_model import LogisticRegression
import json
import pandas as pd


def next_Power_Of_2(n):
    # Initialize a counter to track the number of shifts
    count = 0
    
    # Check if n is already a power of 2
    if n and not (n & (n - 1)):
        return n
    
    # Shift n right until it becomes 0, counting the shifts
    while n != 0:
        n >>= 1
        count += 1
    
    # Return the next power of 2 by shifting 1 left by the count
    return 1 << count

def rgb_to_hsv(r, g, b):
    # Normalize RGB values to the range [0, 1]
    r, g, b = r / 255.0, g / 255.0, b / 255.0
    # Determine the maximum and minimum values among R, G, B
    mx = max(r, g, b)
    mn = min(r, g, b)
    # Calculate the difference between max and min
    df = mx - mn
    # Compute the hue (H) based on the dominant color
    if mx == mn:
        h = 0
    elif mx == r:
        h = (60 * ((g - b) / df) + 360) % 360
    elif mx == g:
        h = (60 * ((b - r) / df) + 120) % 360
    elif mx == b:
        h = (60 * ((r - g) / df) + 240) % 360
    # Calculate the saturation (S) as a percentage
    if mx == 0:
        s = 0
    else:
        s = (df / mx) * 100
    # Calculate the value (V) as a percentage
    v = mx * 100
    # Return the HSV values
    return h, s, v

def product_Equal(n):
    # Check if the number is a single-digit number
    if n < 10:
        return False
    # Initialize products for odd and even positions
    prodOdd = 1; prodEven = 1
    # Loop through the digits of the number
    while n > 0:
        # Extract the last digit and multiply it with prodOdd
        digit = n % 10
        prodOdd *= digit
        # Remove the last digit from the number
        n = n // 10
        # If no digits are left, exit the loop
        if n == 0:
            break
        # Extract the next digit and multiply it with prodEven
        digit = n % 10
        prodEven *= digit
        # Remove the last digit from the number
        n = n // 10
    # Compare the products of odd and even positions
    if prodOdd == prodEven:
        return True
    return False

import re

def remove_spaces(text):
    # This function reduces multiple spaces in the text to a single space
    return (re.sub(' +', ' ', text))

import math

def sumofFactors(n):
    # Check if the number is odd
    if (n % 2 != 0):
        return 0
    
    # Initialize the result to 1
    res = 1
    
    # Iterate through possible factors up to the square root of n
    for i in range(2, (int)(math.sqrt(n)) + 1):
        count = 0
        curr_sum = 1
        curr_term = 1
        
        # Factorize n by dividing it by i
        while (n % i == 0):
            count = count + 1
            n = n // i
            
            # Handle the special case for i = 2 and count = 1
            if (i == 2 and count == 1):
                curr_sum = 0
            
            # Update current term and sum
            curr_term = curr_term * i
            curr_sum = curr_sum + curr_term
        
        # Multiply the result by the current sum
        res = res * curr_sum
    
    # If n is still greater than or equal to 2, multiply the result by (1 + n)
    if (n >= 2):
        res = res * (1 + n)
    
    # Return the final result
    return res

def check_Equality(s):
    # Verify if the first and last characters of the string are identical
    return (ord(s[0]) == ord(s[len(s) - 1]));

def count_Substring_With_Equal_Ends(s):
    # Initialize the result counter to zero
    result = 0;
    # Determine the length of the input string
    n = len(s);
    # Iterate through each character in the string
    for i in range(n):
        # Check all possible substrings starting at position i
        for j in range(1, n - i + 1):
            # If the substring has equal first and last characters, increment the result
            if (check_Equality(s[i:i + j])):
                result += 1;
    # Return the total count of such substrings
    return result;

def sum_of_divisors(n):
    """
    Calculate the sum of all divisors of a given number n.

    Parameters:
    n (int): The number for which we want to find the sum of divisors.
    
    Returns:
    int: The sum of all divisors of n.
    """
    if n <= 0:
        raise ValueError("Input must be a positive integer.")
    
    divisor_sum = 0
    
    # Iterate from 1 to the square root of n
    for i in range(1, int(n**0.5) + 1):
        # Check if i is a divisor of n
        if n % i == 0:
            divisor_sum += i  # Add the divisor
            
            # Check for the corresponding divisor n / i
            if i != n // i:  # Avoid adding the square root twice
                divisor_sum += n // i

    return divisor_sum

def main():
    number = 28  # Example number for which to calculate the sum of divisors
    try:
        result = sum_of_divisors(number)
        print(f"The sum of divisors of {number} is: {result}")
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()

def find_string_length(input_string: str) -> int:
    """
    Calculate the length of a given string.

    Parameters:
    input_string (str): The string whose length is to be calculated.

    Returns:
    int: The length of the string. Returns 0 if the input is None or not a string.
    """
    # Handle edge case: if input is not a string or is None
    if not isinstance(input_string, str):
        return 0

    # Initialize a counter to keep track of the length
    length = 0

    # Iterate through each character in the string and increment the counter
    for _ in input_string:
        length += 1

    return length


# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        "Hello, World!",  # Normal string
        "",               # Empty string
        "12345",          # Numeric string
        None,             # None input
        12345,            # Non-string input
        "   ",            # String with spaces
    ]

    for test in test_cases:
        result = find_string_length(test)
        print(f"Input: {test}")
        print(f"Length: {result}")
        print("---")

def have_opposite_signs(a: int, b: int) -> bool:
    """
    Check if two integers have opposite signs.

    Parameters:
    a (int): The first integer.
    b (int): The second integer.

    Returns:
    bool: True if the integers have opposite signs, False otherwise.
    """
    # Use bitwise XOR to determine if the signs are opposite
    # If the most significant bit (sign bit) is different, the result will be negative
    return (a ^ b) < 0

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (5, -3),    # Opposite signs
        (-10, 10),  # Opposite signs
        (7, 3),     # Same signs
        (-4, -8),   # Same signs
        (0, 0),     # Edge case: both zero
        (0, 5),     # Edge case: one zero
        (-3, 0)     # Edge case: one zero
    ]

    for a, b in test_cases:
        result = have_opposite_signs(a, b)
        print(f"Input: ({a}, {b}) -> Opposite signs? {result}")


if __name__ == "__main__":
    pass
