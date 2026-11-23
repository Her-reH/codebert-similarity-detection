from collections import Counter
import sys
import json
from sklearn.neighbors import KNeighborsClassifier
import math
import pandas as pd
import os
from sklearn.pipeline import Pipeline


from itertools import groupby

def extract_elements(numbers, n):
    # Extract elements that appear exactly 'n' times consecutively
    result = [i for i, j in groupby(numbers) if len(list(j)) == n]
    # Return the filtered list
    return result

def big_sum(nums):
    # Calculate the sum of the largest and smallest numbers in the list
    sum = max(nums) + min(nums)
    # Return the computed sum
    return sum

def find_tuples(test_list, K):
    # Filter tuples where all elements are divisible by K
    res = [sub for sub in test_list if all(ele % K == 0 for ele in sub)]
    # Return the filtered list as a string
    return (str(res))

def odd_position(nums):
    # Check if each element in the list matches the parity of its index
    # nums: list of integers to evaluate
    # Returns: True if all elements satisfy the condition, False otherwise
    return all(nums[i] % 2 == i % 2 for i in range(len(nums)))

def count_ways(n):
    # Initialize two arrays to store intermediate results
    A = [0] * (n + 1)
    B = [0] * (n + 1)
    
    # Base cases for array A
    A[0] = 1
    A[1] = 0
    
    # Base cases for array B
    B[0] = 0
    B[1] = 1
    
    # Iterate through the range to compute values for A and B
    for i in range(2, n + 1):
        # Update A[i] using the recurrence relation
        A[i] = A[i - 2] + 2 * B[i - 1]
        # Update B[i] using the recurrence relation
        B[i] = A[i - 1] + B[i - 2]
    
    # Return the final result from array A
    return A[n]

def sub_list(nums1, nums2):
    # Subtract corresponding elements from nums2 in nums1
    result = map(lambda x, y: x - y, nums1, nums2)
    # Convert the result to a list and return it
    return list(result)

def check(string):
    # Verify if the string contains all five vowels (both uppercase and lowercase)
    if len(set(string).intersection("AEIOUaeiou")) >= 5:
        # Return 'accepted' if all vowels are present
        return 'accepted'
    else:
        # Return 'not accepted' if not all vowels are found
        return "not accepted"

def rotate_right(list1, m, n):
    # Combine the last 'm' elements with the list excluding the last 'n' elements
    result = list1[-(m):] + list1[:-(n)]
    # Return the rotated list
    return result

def count_Char(str, x):
    # Initialize a counter to keep track of occurrences
    count = 0
    # Iterate through the string to count occurrences of x
    for i in range(len(str)):
        if (str[i] == x):
            count += 1
    # Define the total number of repetitions
    n = 10
    # Calculate how many full repetitions of the string fit into n
    repititions = n // len(str)
    # Multiply the count by the number of full repetitions
    count = count * repititions
    # Calculate the remaining characters after full repetitions
    l = n % len(str)
    # Count occurrences of x in the remaining characters
    for i in range(l):
        if (str[i] == x):
            count += 1
    # Return the total count of x
    return count

def even_ele(test_tuple, even_fnc): 
    # Initialize an empty tuple to store the result
    res = tuple() 
    # Iterate through each element in the input tuple
    for ele in test_tuple: 
        # If the element is a tuple, recursively process it
        if isinstance(ele, tuple): 
            res += (even_ele(ele, even_fnc), ) 
        # If the element satisfies the even function, add it to the result
        elif even_fnc(ele): 
            res += (ele, ) 
    # Return the final result tuple
    return res 

def extract_even(test_tuple):
    # Use the even_ele function to extract even elements
    res = even_ele(test_tuple, lambda x: x % 2 == 0)
    # Return the resulting tuple
    return (res)

import re

def start_withp(words):
    # Iterate through each word in the list
    for w in words:
        # Use regex to match words starting with 'P'
        m = re.match("(P\w+)\W(P\w+)", w)
        # If a match is found, return the groups
        if m:
            return m.groups()

import re

def snake_to_camel(snake_str: str) -> str:
    """
    Convert a snake case string to camel case using regex.

    Parameters:
    snake_str (str): The snake case string to convert.

    Returns:
    str: The converted camel case string.
    """
    # Handle edge case: empty string
    if not snake_str:
        return snake_str

    # Use regex to replace underscores and capitalize the following letter
    camel_str = re.sub(r'_([a-zA-Z])', lambda match: match.group(1).upper(), snake_str)

    # Ensure the first character is lowercase (camel case convention)
    camel_str = camel_str[0].lower() + camel_str[1:]

    return camel_str

# Example usage
if __name__ == "__main__":
    test_cases = [
        "hello_world",  # Normal case
        "this_is_a_test",  # Multiple underscores
        "single",  # No underscores
        "",  # Empty string
        "_leading_underscore",  # Leading underscore
        "trailing_underscore_",  # Trailing underscore
        "multiple__underscores",  # Consecutive underscores
    ]

    for test in test_cases:
        result = snake_to_camel(test)
        print(f"Input: '{test}'")
        print(f"Output: '{result}'")
        print("---")


if __name__ == "__main__":
    pass
