from collections import Counter
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import sys
from sklearn.preprocessing import StandardScaler
import os
import numpy as np


import re

def remove_multiple_spaces(text1):
    # This function reduces multiple spaces in the input text to a single space
    return (re.sub(' +', ' ', text1))

from operator import itemgetter

def index_on_inner_list(list_data, index_no):
    # Sort the list based on the specified inner index
    result = sorted(list_data, key=itemgetter(index_no))
    # Return the sorted list
    return result

def find_Max_Len_Even(input_str):
    # Determine the length of the input string
    n = len(input_str)
    # Initialize variables for tracking positions and lengths
    i = 0
    currlen = 0
    maxlen = 0
    st = -1
    # Iterate through the string to find the longest even-length word
    while (i < n):
        # Check for a space to identify word boundaries
        if (input_str[i] == ' '):
            # If the current word length is even, update maxlen if necessary
            if (currlen % 2 == 0):
                if (maxlen < currlen):
                    maxlen = currlen
                    st = i - currlen
            # Reset current word length for the next word
            currlen = 0
        else:
            # Increment the current word length
            currlen += 1
        # Move to the next character
        i += 1
    # Check the last word in case it's the longest even-length word
    if (currlen % 2 == 0):
        if (maxlen < currlen):
            maxlen = currlen
            st = i - currlen
    # If no even-length word is found, return "-1"
    if (st == -1):
        return "-1"
    # Return the longest even-length word
    return input_str[st: st + maxlen]

def perimeter_triangle(a, b, c):
    # Calculate the perimeter of a triangle by summing its sides
    perimeter = a + b + c
    # Return the computed perimeter
    return perimeter

import re

def road_rd(street):
    # Replace 'Road' at the end of the string with 'Rd.'
    return (re.sub('Road$', 'Rd.', street))

from array import array

def negative_count(nums):
    # Determine the total number of elements in the array
    n = len(nums)
    # Initialize a counter for negative numbers
    n1 = 0
    # Iterate through each element in the array
    for x in nums:
        # Check if the current element is negative
        if x < 0:
            # Increment the counter if the element is negative
            n1 += 1
        else:
            # Do nothing if the element is non-negative
            None
    # Return the proportion of negative numbers, rounded to 2 decimal places
    return round(n1/n, 2)

def max_sum_of_three_consecutive(arr, n):
    # Initialize a list to store cumulative sums
    sum = [0 for k in range(n)]
    
    # Handle the case when the array has at least one element
    if n >= 1:
        sum[0] = arr[0]
    
    # Handle the case when the array has at least two elements
    if n >= 2:
        sum[1] = arr[0] + arr[1]
    
    # Handle the case when the array has more than two elements
    if n > 2:
        sum[2] = max(sum[1], max(arr[1] + arr[2], arr[0] + arr[2]))
    
    # Compute the maximum sum for the rest of the array
    for i in range(3, n):
        sum[i] = max(max(sum[i-1], sum[i-2] + arr[i]), arr[i] + arr[i-1] + sum[i-3])
    
    # Return the maximum sum for the entire array
    return sum[n-1]

def surfacearea_cuboid(l, w, h):
    # Compute the total surface area of a cuboid
    SA = 2 * (l * w + l * h + w * h)
    # Return the calculated surface area
    return SA

def cube_Sum(n):
    # Initialize the sum variable to store the result
    sum = 0
    # Iterate through the range from 1 to n (inclusive)
    for i in range(1, n + 1):
        # Calculate the cube of the even number (2*i) and add it to the sum
        sum += (2 * i) * (2 * i) * (2 * i)
    # Return the final sum of cubes
    return sum

from collections import defaultdict

def grouping_dictionary(l):
    # Create a defaultdict to store grouped values
    d = defaultdict(list)
    # Iterate through the list of key-value pairs
    for k, v in l:
        # Append the value to the corresponding key in the dictionary
        d[k].append(v)
    # Return the grouped dictionary
    return d

import re

def starts_and_ends_with_same_char(input_string: str) -> bool:
    """
    Check if the given string starts and ends with the same character using regex.

    Parameters:
    input_string (str): The string to check.

    Returns:
    bool: True if the string starts and ends with the same character, False otherwise.
    """
    # Handle edge case: empty string
    if not input_string:
        return False

    # Use regex to match the first and last character
    # ^ asserts the start of the string, . matches any character, \1 matches the same character at the end
    pattern = r'^(.).*\1$'

    # Search for the pattern in the input string
    match = re.match(pattern, input_string)

    # Return True if a match is found, otherwise False
    return bool(match)

# Example usage
if __name__ == "__main__":
    test_cases = [
        "hello",  # False
        "abba",   # True
        "a",      # True (single character)
        "",       # False (empty string)
        "12321",  # True
        "abcde",  # False
        "racecar" # True
    ]

    for test in test_cases:
        result = starts_and_ends_with_same_char(test)
        print(f"Input: '{test}'")
        print(f"Result: {result}")
        print("---")

def count_odd_rotations(binary_string):
    """
    Count the number of rotations of a binary string that represent an odd value.

    :param binary_string: A string consisting of '0's and '1's
    :return: The count of rotations with odd value
    """
    # Validate input
    if not isinstance(binary_string, str) or any(char not in '01' for char in binary_string):
        raise ValueError("Input must be a binary string consisting of '0's and '1's.")
    
    # Count the number of '1's in the binary string
    count_of_ones = binary_string.count('1')
    
    # Each '1' will correspond to a valid rotation that ends with '1'
    return count_of_ones

def main():
    # Example binary strings to test the function
    binary_strings = ["1100", "1011", "0000", "1111", "1001"]
    
    for binary_string in binary_strings:
        odd_rotation_count = count_odd_rotations(binary_string)
        print(f"The count of rotations of '{binary_string}' with odd value is: {odd_rotation_count}")

if __name__ == "__main__":
    main()

def sum_series(n: int) -> int:
    """
    Calculate the sum of the series n + (n-2) + (n-4) + ... until the term is <= 0.

    Parameters:
    n (int): The starting positive integer.

    Returns:
    int: The sum of the series.
    """
    # Handle edge case where n is less than or equal to 0
    if n <= 0:
        return 0

    total = 0  # Initialize the total sum
    current = n  # Start with the first term, which is n

    # Loop until the current term is less than or equal to 0
    while current > 0:
        total += current  # Add the current term to the total
        current -= 2  # Subtract 2 to get the next term

    return total


# Test cases to verify the solution
if __name__ == "__main__":
    test_cases = [
        7,  # Expected: 7 + 5 + 3 + 1 = 16
        6,  # Expected: 6 + 4 + 2 = 12
        1,  # Expected: 1
        0,  # Expected: 0
        -3, # Expected: 0
        10  # Expected: 10 + 8 + 6 + 4 + 2 = 30
    ]

    for n in test_cases:
        result = sum_series(n)
        print(f"Input: {n}, Sum of series: {result}")


if __name__ == "__main__":
    pass
