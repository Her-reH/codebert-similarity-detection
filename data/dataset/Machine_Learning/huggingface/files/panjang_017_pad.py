from collections import Counter
import os
import math
import json
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import joblib
from sklearn.preprocessing import StandardScaler
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def str_to_tuple(test_str):
    # Convert the input string into a tuple of integers
    res = tuple(map(int, test_str.split(', ')))
    # Return the resulting tuple
    return res

def volume_cube(l):
    # Calculate the volume of a cube using the formula l^3
    volume = l * l * l
    # Return the computed volume
    return volume

def check_Concat(str1, str2):
    # Determine the lengths of the two input strings
    N = len(str1)
    M = len(str2)
    # Check if the length of str1 is divisible by the length of str2
    if (N % M != 0):
        return False
    # Iterate through each character of str1
    for i in range(N):
        # Compare characters of str1 with corresponding characters in str2
        if (str1[i] != str2[i % M]):
            return False
    # If all checks pass, return True
    return True

def unique_sublists(list1):
    # Initialize an empty dictionary to store results
    result = {}
    # Iterate through each sublist in the input list
    for l in list1:
        # Use tuple as key and append 1 to the list
        result.setdefault(tuple(l), list()).append(1)
    # Sum the counts for each unique sublist
    for a, b in result.items():
        result[a] = sum(b)
    # Return the final dictionary with counts
    return result

def Sum(N):
    # Initialize a list to store the sum of prime divisors for each number up to N
    SumOfPrimeDivisors = [0]*(N + 1)
    
    # Iterate through all numbers from 2 to N
    for i in range(2, N + 1):
        # Check if the current number is a prime (sum of divisors is still 0)
        if (SumOfPrimeDivisors[i] == 0):
            # For each multiple of the prime, add the prime to its sum of divisors
            for j in range(i, N + 1, i):
                SumOfPrimeDivisors[j] += i
    
    # Return the sum of prime divisors for the number N
    return SumOfPrimeDivisors[N]

def min_product_tuple(list1):
    # Find the smallest absolute product of pairs in the list
    result_min = min([abs(x * y) for x, y in list1])
    # Return the minimum product value
    return result_min

def count(s, c):
    # Initialize a counter to keep track of occurrences
    res = 0
    # Iterate through each character in the string
    for i in range(len(s)):
        # Check if the current character matches the target character
        if (s[i] == c):
            # Increment the counter if a match is found
            res = res + 1
    # Return the total count of occurrences
    return res

def first_odd(nums):
    # Find the first odd number in the list
    # If no odd number is found, return -1
    first_odd = next((el for el in nums if el % 2 != 0), -1)
    return first_odd

def sum_Square(n):
    # Start with the first integer
    i = 1
    # Loop while the square of i is less than or equal to n
    while i*i <= n:
        # Start with the first integer for j
        j = 1
        # Loop while the square of j is less than or equal to n
        while (j*j <= n):
            # Check if the sum of squares of i and j equals n
            if (i*i + j*j == n):
                # Return True if the condition is met
                return True
            # Increment j by 1
            j = j + 1
        # Increment i by 1
        i = i + 1
    # Return False if no such pair is found
    return False

def square_perimeter(a):
    # Computes the perimeter of a square given its side length 'a'
    perimeter = 4 * a
    # Returns the calculated perimeter
    return perimeter

def power(a, b):
    # If the exponent is 0, the result is always 1
    if b == 0:
        return 1
    # If the base is 0, the result is always 0
    elif a == 0:
        return 0
    # If the exponent is 1, the result is the base itself
    elif b == 1:
        return a
    # Recursively calculate the power
    else:
        return a * power(a, b - 1)

def max_sum_increasing_subsequence(arr, n): 
    # Initialize the maximum sum to 0
    max = 0
    # Create a list to store the maximum sum of increasing subsequence up to each index
    msis = [0 for x in range(n)] 
    # Copy the original array values to the msis list
    for i in range(n): 
        msis[i] = arr[i] 
    # Compute the maximum sum of increasing subsequence
    for i in range(1, n): 
        for j in range(i): 
            # Update msis[i] if arr[i] is greater than arr[j] and msis[i] is less than msis[j] + arr[i]
            if (arr[i] > arr[j] and
                msis[i] < msis[j] + arr[i]): 
                msis[i] = msis[j] + arr[i] 
    # Find the maximum value in the msis list
    for i in range(n): 
        if max < msis[i]: 
            max = msis[i] 
    # Return the maximum sum
    return max

def gcd(x, y):
    # Initialize the greatest common divisor to 1
    gcd = 1
    # Check if y is a divisor of x
    if x % y == 0:
        return y
    # Iterate from half of y downwards to find the GCD
    for k in range(int(y / 2), 0, -1):
        # Check if k divides both x and y
        if x % k == 0 and y % k == 0:
            gcd = k
            break  # Exit the loop once GCD is found
    # Return the calculated GCD
    return gcd

def round_to_nearest_multiple(number: float, multiple: float) -> float:
    """
    Rounds the given number to the nearest multiple of a specific number.

    Parameters:
    number (float): The number to be rounded.
    multiple (float): The multiple to round the number to.

    Returns:
    float: The rounded number.
    """
    # Handle edge case where multiple is zero to avoid division by zero
    if multiple == 0:
        raise ValueError("Multiple cannot be zero.")

    # Calculate the nearest multiple
    rounded_number = round(number / multiple) * multiple

    return rounded_number

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (15, 5),    # 15 is already a multiple of 5
        (17, 5),    # 17 rounds to 15
        (18, 5),    # 18 rounds to 20
        (12.3, 2),  # 12.3 rounds to 12
        (13.7, 2),  # 13.7 rounds to 14
        (0, 10),    # 0 is already a multiple of 10
        (-15, 5),   # -15 is already a multiple of 5
        (-17, 5),   # -17 rounds to -15
    ]

    for number, multiple in test_cases:
        try:
            result = round_to_nearest_multiple(number, multiple)
            print(f"Number: {number}, Multiple: {multiple} -> Rounded: {result}")
        except ValueError as e:
            print(f"Error: {e}")

def find_words_starting_with_a_or_e(input_string: str) -> list:
    """
    Find all words in a given string that start with 'a' or 'e' (case-insensitive).

    Parameters:
    input_string (str): The input string to search for words.

    Returns:
    list: A list of words starting with 'a' or 'e'.
    """
    # Handle edge case: empty string
    if not input_string:
        return []

    # Split the string into words
    words = input_string.split()

    # Initialize an empty list to store matching words
    matching_words = []

    # Iterate through each word in the list
    for word in words:
        # Check if the word starts with 'a' or 'e' (case-insensitive)
        if word.lower().startswith(('a', 'e')):
            matching_words.append(word)

    return matching_words


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_strings = [
        "Apple and banana are fruits",  # Normal case
        "Elephant eats apples",         # Words starting with 'e'
        "No matching words here",       # No matches
        "",                             # Empty string
        "A single word",                # Single word
        "a e A E",                      # Multiple single-letter matches
        "123 apple! @eagle",            # Words with special characters
    ]

    for test in test_strings:
        result = find_words_starting_with_a_or_e(test)
        print(f"Input: '{test}'")
        print(f"Matching words: {result}")
        print("---")


if __name__ == "__main__":
    pass
