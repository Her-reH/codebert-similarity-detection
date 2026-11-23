import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from collections import Counter
from sklearn.linear_model import LogisticRegression
import math
from sklearn.preprocessing import StandardScaler
import joblib
import random
from pathlib import Path


def list_to_float(test_list):
    res = []  # Initialize the result list
    for tup in test_list:  # Iterate over each tuple in the input list
        temp = []  # Initialize a temporary list for processing
        for ele in tup:  # Iterate over each element in the tuple
            if ele.isalpha():  # Check if the element is alphabetic
                temp.append(ele)  # Append the alpha element to the temp list
            else:
                temp.append(float(ele))  # Convert and append the numeric element
        res.append((temp[0], temp[1]))  # Append the processed tuple to the result list
    return str(res)  # Return the result as a string

def Repeat(x):
    repeated = []
    _size = len(x)
    
    for i in range(_size):
        for j in range(i + 1, _size):
            if x[i] == x[j] and x[i] not in repeated:
                repeated.append(x[i])
    
    return repeated

def add_str(test_tup, K):
    res = []
    for sub in test_tup:
        res.extend([sub, K])
    return res

def difference(n):
    # Calculate the sum of the first n natural numbers
    sum_n = (n * (n + 1)) // 2
    # Compute the result using the sum
    result = sum_n * (sum_n - 1)
    return result

def _sum(arr):
    result = 0
    for value in arr:
        result = result + value
    return result

def check_element(test_tup, check_list):
    res = False
    for ele in check_list:
        if ele in test_tup:
            res = True
            break
    return res

def Sort(sub_li):
    # Sort the list based on the second element of each sublist
    sorted_list = sorted(sub_li, key=lambda x: x[1])
    return sorted_list

def eulerian_num(n, m):
    if n == 0 or m >= n:
        return 0
    if m == 0:
        return 1
    first_term = (n - m) * eulerian_num(n - 1, m - 1)
    second_term = (m + 1) * eulerian_num(n - 1, m)
    return first_term + second_term

def remove_Occ(s, ch):
    # Remove the first occurrence of the character
    for i in range(len(s)):
        if s[i] == ch:
            s = s[:i] + s[i+1:]
            break
    
    # Remove the last occurrence of the character
    for j in range(len(s) - 1, -1, -1):
        if s[j] == ch:
            s = s[:j] + s[j+1:]
            break
    
    return s

def validate(n):
    for i in range(10):
        count = 0
        temp = n
        while temp:
            if temp % 10 == i:
                count += 1
            temp //= 10
            if count > i:
                return False
    return True

def sequential_search(arr: list, target: int) -> int:
    """
    Perform a sequential search to find the target element in the given array.

    Parameters:
    arr (list): The list of elements to search through.
    target (int): The element to search for.

    Returns:
    int: The index of the target element if found, otherwise -1.
    """
    # Iterate through each element in the array
    for index, element in enumerate(arr):
        # Check if the current element matches the target
        if element == target:
            return index  # Return the index if found

    # If the loop completes without finding the target, return -1
    return -1

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        ([1, 2, 3, 4, 5], 3),  # Target is in the middle
        ([10, 20, 30, 40], 10),  # Target is the first element
        ([5, 15, 25, 35], 35),  # Target is the last element
        ([1, 3, 5, 7], 2),  # Target is not in the array
        ([], 5),  # Empty array
        ([8, 8, 8, 8], 8),  # All elements are the same
    ]

    for arr, target in test_cases:
        result = sequential_search(arr, target)
        print(f"Array: {arr}, Target: {target}")
        print(f"Result: {'Found at index ' + str(result) if result != -1 else 'Not found'}")
        print("---")

def count_true_booleans(boolean_list: list) -> int:
    """
    Count the number of True values in a given list of booleans.

    Parameters:
    boolean_list (list): A list containing boolean values (True/False).

    Returns:
    int: The count of True values in the list.
    """
    # Edge case: If the list is empty, return 0
    if not boolean_list:
        return 0

    # Use the built-in `sum` function to count True values
    # In Python, True is equivalent to 1 and False to 0, so summing works
    return sum(boolean_list)

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [True, False, True, True],  # Normal case
        [],                         # Empty list
        [False, False, False],      # No True values
        [True, True, True],         # All True values
        [True, False, True, False]  # Mixed values
    ]

    for test in test_cases:
        result = count_true_booleans(test)
        print(f"Input: {test}")
        print(f"Count of True values: {result}")
        print("---")


if __name__ == "__main__":
    pass
