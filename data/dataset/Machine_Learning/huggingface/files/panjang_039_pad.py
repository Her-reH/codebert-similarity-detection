from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pandas as pd
import sys
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier


import re

def remove_lowercase(str1):
  remove_lower = lambda text: re.sub('[a-z]', '', text)
  result =  remove_lower(str1)
  return (result)

def lateralsurface_cube(l):
    LSA = 4 * (l * l)
    return LSA

def max_product_tuple(list1):
    result_max = max([abs(x * y) for x, y in list1])
    return result_max

def max_sub_array_sum_repeated(a, n, k):
    max_so_far = -2147483648
    max_ending_here = 0
    for i in range(n * k):
        max_ending_here = max_ending_here + a[i % n]
        if max_so_far < max_ending_here:
            max_so_far = max_ending_here
        if max_ending_here < 0:
            max_ending_here = 0
    return max_so_far

def get_Number(n, k): 
    arr = [0] * n; 
    i = 0; 
    odd = 1; 
    while (odd <= n):   
        arr[i] = odd; 
        i += 1; 
        odd += 2;
    even = 2; 
    while (even <= n): 
        arr[i] = even; 
        i += 1;
        even += 2; 
    return arr[k - 1];

import re

def pass_validity(p):
    x = True
    while x:  
        if (len(p)<6 or len(p)>12):
            break
        elif not re.search("[a-z]",p):
            break
        elif not re.search("[0-9]",p):
            break
        elif not re.search("[A-Z]",p):
            break
        elif not re.search("[$#@]",p):
            break
        elif re.search("\s",p):
            break
        else:
            return True
            x=False
            break

    if x:
        return False

import heapq as hq

def raw_heap(rawheap):
    hq.heapify(rawheap)
    return rawheap

from collections import Counter

def max_char(str1):
    temp = Counter(str1)
    max_char = max(temp, key = temp.get)
    return max_char

def comb_sort(nums):


    shrink_fact = 1.3


    gaps = len(nums)


    swapped = True


    i = 0


    while gaps > 1 or swapped:


        gaps = int(float(gaps) / shrink_fact)


        swapped = False


        i = 0


        while gaps + i < len(nums):


            if nums[i] > nums[i+gaps]:


                nums[i], nums[i+gaps] = nums[i+gaps], nums[i]


                swapped = True


            i += 1


    return nums

import datetime

def check_date(m, d, y):
    try:
        m, d, y = map(int, (m, d, y))
        datetime.date(y, m, d)
        return True
    except ValueError:
        return False

def longest_increasing_subsequence(arr):
    n = len(arr)
    longest_increasing_subsequence = [1] * n
    for i in range(1, n):
        for j in range(0, i):
            if arr[i] > arr[j] and longest_increasing_subsequence[i] < longest_increasing_subsequence[j] + 1:
                longest_increasing_subsequence[i] = longest_increasing_subsequence[j] + 1
    maximum = 0
    for i in range(n):
        maximum = max(maximum, longest_increasing_subsequence[i])
    return maximum

def count_digits(num1, num2):
    number = num1 + num2
    count = 0
    while (number > 0):
        number = number // 10
        count = count + 1
    return count

import re

def remove_whitespaces(text1):
    return (re.sub(r'\s+', '', text1))

def find_odd_occurrence(arr: list) -> int:
    """
    Find the number that occurs an odd number of times in the given array.

    Parameters:
    arr (list): A list of integers where all numbers occur even times except one.

    Returns:
    int: The number that occurs an odd number of times.

    Explanation:
    - XOR operation is used because:
      - XOR of a number with itself is 0 (e.g., 5 ^ 5 = 0).
      - XOR of a number with 0 is the number itself (e.g., 5 ^ 0 = 5).
    - When we XOR all numbers in the array, numbers occurring even times cancel out,
      and the number occurring odd times remains.
    """
    result = 0  # Initialize result to 0
    for num in arr:
        result ^= num  # XOR each number with the result
    return result

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [1, 2, 2, 3, 3],  # Expected output: 1
        [4, 4, 5, 5, 6],  # Expected output: 6
        [7, 7, 7],        # Expected output: 7
        [1, 1, 2, 2, 3],  # Expected output: 3
        [10],             # Expected output: 10
    ]

    for test in test_cases:
        print(f"Input: {test}")
        print(f"Number occurring odd times: {find_odd_occurrence(test)}")
        print("---")

from collections import Counter

def can_rearrange_string(s: str) -> bool:
    """
    Check if the letters of a given string can be rearranged so that no two adjacent characters are the same.

    Parameters:
    s (str): The input string.

    Returns:
    bool: True if such a rearrangement is possible, False otherwise.
    """
    # Edge case: If the string is empty or has only one character, it's trivially valid
    if not s or len(s) == 1:
        return True

    # Count the frequency of each character in the string
    char_counts = Counter(s)

    # Find the maximum frequency of any character
    max_freq = max(char_counts.values())

    # If the maximum frequency is more than half the length of the string + 1,
    # it's impossible to rearrange the string without adjacent duplicates
    if max_freq > (len(s) + 1) // 2:
        return False

    # Otherwise, it's possible to rearrange the string
    return True

# Test cases
if __name__ == "__main__":
    test_cases = [
        "aab",       # Possible: "aba"
        "aaab",      # Not possible
        "abc",       # Possible: "abc", "acb", etc.
        "aabb",      # Possible: "abab"
        "aaaabc",    # Not possible
        "",          # Trivially possible
        "a",         # Trivially possible
        "aaabbb",    # Possible: "ababab"
    ]

    for test in test_cases:
        result = can_rearrange_string(test)
        print(f"Input: '{test}'")
        print(f"Can rearrange: {result}")
        print("---")

def same_number_of_digits(num1: int, num2: int) -> bool:
    """
    Check if two numbers have the same number of digits.

    Parameters:
    num1 (int): The first number to compare.
    num2 (int): The second number to compare.

    Returns:
    bool: True if both numbers have the same number of digits, False otherwise.
    """
    # Handle edge case: negative numbers by converting to absolute value
    num1 = abs(num1)
    num2 = abs(num2)

    # Convert numbers to strings and compare their lengths
    return len(str(num1)) == len(str(num2))

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (123, 456),       # Same number of digits
        (1234, 567),      # Different number of digits
        (-123, 456),      # Negative number with same digits
        (0, 0),           # Both numbers are zero
        (123, -1234),     # Negative number with different digits
        (99999, 100000)   # Edge case with one digit difference
    ]

    for num1, num2 in test_cases:
        result = same_number_of_digits(num1, num2)
        print(f"Numbers: {num1}, {num2} -> Same number of digits? {result}")


if __name__ == "__main__":
    pass
