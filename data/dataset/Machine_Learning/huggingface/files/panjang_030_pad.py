import os
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from pathlib import Path


def count_bidirectional(test_list):
    # Initialize a counter to track bidirectional pairs
    res = 0
    # Iterate through each element in the list
    for idx in range(0, len(test_list)):
        # Compare with every subsequent element
        for iidx in range(idx + 1, len(test_list)):
            # Check if the pair is bidirectional
            if test_list[iidx][0] == test_list[idx][1] and test_list[idx][1] == test_list[iidx][0]:
                # Increment the counter if a bidirectional pair is found
                res += 1
    # Return the total count as a string
    return (str(res))

import re

def end_num(string):
    # Define a regex pattern to check if the string ends with a digit
    pattern = re.compile(r".*[0-9]$")
    # Return True if the pattern matches the string, otherwise False
    if pattern.match(string):
        return True
    else:
        return False

def find_platform(arr, dep, n):
    # Sort the arrival and departure times
    arr.sort()
    dep.sort()
    
    # Initialize the number of platforms needed and the result
    plat_needed = 1
    result = 1
    
    # Initialize pointers for arrival and departure arrays
    i = 1
    j = 0
    
    # Traverse through the arrival and departure arrays
    while (i < n and j < n):
        # If the next event is an arrival, increment platforms needed
        if (arr[i] <= dep[j]):
            plat_needed += 1
            i += 1
        # If the next event is a departure, decrement platforms needed
        elif (arr[i] > dep[j]):
            plat_needed -= 1
            j += 1
        
        # Update the result if the current platforms needed exceed the previous maximum
        if (plat_needed > result):
            result = plat_needed
    
    # Return the minimum number of platforms required
    return result

def multiply_int(x, y):
    # Handle negative values of y by converting them to positive
    if y < 0:
        return -multiply_int(x, -y)
    # Base case: multiplying by 0 results in 0
    elif y == 0:
        return 0
    # Base case: multiplying by 1 returns the number itself
    elif y == 1:
        return x
    # Recursive case: add x to the result of multiplying x by (y - 1)
    else:
        return x + multiply_int(x, y - 1)

import math

def get_Pos_Of_Right_most_Set_Bit(n):
    # Calculate the position of the rightmost set bit in n
    return int(math.log2(n&-n)+1)

def set_Right_most_Unset_Bit(n):
    # Handle the case when n is 0
    if (n == 0):
        return 1
    # Check if all bits are set (n is of the form 2^k - 1)
    if ((n & (n + 1)) == 0):
        return n
    # Find the position of the rightmost unset bit
    pos = get_Pos_Of_Right_most_Set_Bit(~n)
    # Set the rightmost unset bit and return the result
    return ((1 << (pos - 1)) | n)

def concatenate_elements(list):
    # Initialize an empty string to store the result
    ans = ' '
    # Iterate through each element in the list
    for i in list:
        # Append the current element to the result string
        ans = ans + ' ' + i
    # Return the final concatenated string
    return (ans)

def permutation_coefficient(n, k): 
    # Create a 2D list to store permutation values
    P = [[0 for i in range(k + 1)] 
            for j in range(n + 1)] 
    
    # Iterate through each row and column to compute values
    for i in range(n + 1): 
        for j in range(min(i, k) + 1): 
            # Base case: P(i, 0) is always 1
            if (j == 0): 
                P[i][j] = 1
            else: 
                # Recurrence relation for permutation coefficient
                P[i][j] = P[i - 1][j] + ( 
                        j * P[i - 1][j - 1]) 
            # Initialize the next column to 0 if j < k
            if (j < k): 
                P[i][j + 1] = 0
    # Return the final permutation coefficient
    return P[n][k]

def check_subset(list1, list2):
    # Verify if all elements in list2 are present in list1
    return all(map(list1.__contains__, list2))

def find_Points(l1, r1, l2, r2):
    # Determine the smallest left boundary if they differ, otherwise return -1
    x = min(l1, l2) if (l1 != l2) else -1
    # Determine the largest right boundary if they differ, otherwise return -1
    y = max(r1, r2) if (r1 != r2) else -1
    # Return the calculated points
    return (x, y)

def test_distinct(data):
    # Check if the length of the list matches the length of its unique elements
    if len(data) == len(set(data)):
        # If true, all elements are distinct
        return True
    else:
        # If false, there are duplicate elements
        return False

import re

def change_date_format(dt):
    # This function swaps the year, month, and day in a date string.
    # Input: A date string in the format YYYY-MM-DD.
    # Output: The date string reformatted as DD-MM-YYYY.
    return re.sub(r'(\d{4})-(\d{1,2})-(\d{1,2})', '\\3-\\2-\\1', dt)

def check_Even_Parity(x): 
    # Initialize a counter for the number of set bits
    parity = 0
    # Loop until all bits are processed
    while (x != 0): 
        # Clear the least significant set bit
        x = x & (x - 1) 
        # Increment the parity counter
        parity += 1
    # Check if the count of set bits is even
    if (parity % 2 == 0): 
        return True
    else: 
        return False

def remove_parenthesis_area(s: str) -> str:
    """
    Removes the parenthesis area in a string, including the parentheses themselves.

    Parameters:
    s (str): The input string containing parentheses.

    Returns:
    str: The string with the parenthesis area removed.
    """
    # Find the indices of the opening and closing parentheses
    open_index = s.find('(')
    close_index = s.find(')')

    # If both parentheses are found, remove the substring between them (including the parentheses)
    if open_index != -1 and close_index != -1:
        # Ensure the closing parenthesis comes after the opening one
        if close_index > open_index:
            return s[:open_index] + s[close_index + 1:]
        else:
            # If the closing parenthesis comes before the opening one, return the original string
            return s
    else:
        # If one or both parentheses are missing, return the original string
        return s

# Example usage
if __name__ == "__main__":
    test_cases = [
        "Hello (world)!",  # Normal case
        "No parentheses here",  # No parentheses
        "Only (open parenthesis",  # Missing closing parenthesis
        "Only closing parenthesis)",  # Missing opening parenthesis
        "Multiple (parentheses) (here)",  # Multiple parentheses (only first pair is removed)
        "(Nested (parentheses))",  # Nested parentheses
        "Empty () parentheses",  # Empty parentheses
        ")(Wrong order)("  # Parentheses in wrong order
    ]

    for test in test_cases:
        result = remove_parenthesis_area(test)
        print(f"Input: {test}")
        print(f"Output: {result}")
        print("---")

def find_similar_elements(tuple_list1, tuple_list2):
    """
    Find the common elements between two tuple lists.

    Parameters:
    tuple_list1 (list of tuples): The first list of tuples.
    tuple_list2 (list of tuples): The second list of tuples.

    Returns:
    list of tuples: A list of tuples that are common in both input lists.
    """
    # Convert both lists of tuples to sets for efficient comparison
    set1 = set(tuple_list1)
    set2 = set(tuple_list2)

    # Find the intersection of the two sets (common elements)
    common_elements = set1.intersection(set2)

    # Convert the result back to a list of tuples and return it
    return list(common_elements)

# Example usage
if __name__ == "__main__":
    # Test cases
    list1 = [(1, 2), (3, 4), (5, 6)]
    list2 = [(3, 4), (5, 6), (7, 8)]
    list3 = [(1, 2), (2, 3)]
    list4 = [(2, 3), (3, 4)]

    # Test 1: Common elements exist
    print("Test 1:")
    print("List 1:", list1)
    print("List 2:", list2)
    print("Common elements:", find_similar_elements(list1, list2))
    print("---")

    # Test 2: Common elements exist
    print("Test 2:")
    print("List 3:", list3)
    print("List 4:", list4)
    print("Common elements:", find_similar_elements(list3, list4))
    print("---")

    # Test 3: No common elements
    print("Test 3:")
    print("List 1:", list1)
    print("List 4:", list4)
    print("Common elements:", find_similar_elements(list1, list4))
    print("---")


if __name__ == "__main__":
    pass
