import numpy as np
import matplotlib.pyplot as plt
from sklearn.neighbors import KNeighborsClassifier
import math
import sys
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
import random


def check_tuples(test_tuple, K):
    # Verify if all elements in test_tuple are present in K
    res = all(ele in K for ele in test_tuple)
    # Return the result of the check
    return (res)

import cmath

def len_complex(a, b):
    # Create a complex number using the given real and imaginary parts
    cn = complex(a, b)
    # Calculate the magnitude (length) of the complex number
    length = abs(cn)
    # Return the computed magnitude
    return length

def find_Sum(arr, n):
    # Sort the array to process elements in ascending order
    arr.sort()
    # Initialize the sum with the first element of the sorted array
    sum = arr[0]
    # Iterate through the array to add unique elements to the sum
    for i in range(0, n - 1):
        # Check if the current element is different from the next one
        if (arr[i] != arr[i + 1]):
            # Add the next unique element to the sum
            sum = sum + arr[i + 1]
    # Return the final sum of unique elements
    return sum

def max_Abs_Diff(arr, n):
    # Initialize minEle and maxEle with the first element of the array
    minEle = arr[0]
    maxEle = arr[0]
    # Iterate through the array to find the minimum and maximum elements
    for i in range(1, n):
        minEle = min(minEle, arr[i])
        maxEle = max(maxEle, arr[i])
    # Return the absolute difference between the maximum and minimum elements
    return (maxEle - minEle)

def is_decimal(num):
    # Import the regular expression module
    import re
    # Define a regex pattern to match decimal numbers with up to 2 decimal places
    dnumre = re.compile(r"""^[0-9]+(\.[0-9]{1,2})?$""")
    # Search for the pattern in the input string
    result = dnumre.search(num)
    # Return True if a match is found, otherwise False
    return bool(result)

def unique_Characters(str):
    # Iterate through each character in the string
    for i in range(len(str)):
        # Compare the current character with the remaining characters
        for j in range(i + 1, len(str)):
            # If a duplicate is found, return False
            if (str[i] == str[j]):
                return False
    # If no duplicates are found, return True
    return True

def count_Squares(m, n):
    # Swap m and n if n is smaller than m
    if n < m:
        temp = m
        m = n
        n = temp
    # Calculate the total number of squares in the grid
    return ((m * (m + 1) * (2 * m + 1) / 6 + (n - m) * m * (m + 1) / 2))

from collections import Counter

def count_Occurrence(tup, lst):
    # Initialize a counter to track occurrences
    count = 0
    # Iterate through each element in the tuple
    for item in tup:
        # Check if the item exists in the list
        if item in lst:
            # Increment the counter if a match is found
            count += 1
    # Return the total count of occurrences
    return count

def reverse_words(s):
    # Split the string into words, reverse their order, and join them back with spaces
    return ' '.join(reversed(s.split()))

def sum_Natural(n):
    # Computes the sum of the first n natural numbers using a formula
    sum = (n * (n + 1))
    return int(sum)

def sum_Even(l, r):
    # Calculates the sum of even numbers between l and r
    return (sum_Natural(int(r / 2)) - sum_Natural(int((l - 1) / 2)))

def count_odd(array_nums):
    # Determine the number of odd elements in the given list
    count_odd = len(list(filter(lambda x: (x % 2 != 0), array_nums)))
    # Return the count of odd numbers
    return count_odd

from collections import deque

def check_expression(exp):
    # Check if the length of the expression is odd
    if len(exp) & 1:
        return False
    # Initialize a stack to keep track of opening brackets
    stack = deque()
    # Iterate through each character in the expression
    for ch in exp:
        # If the character is an opening bracket, push it onto the stack
        if ch == '(' or ch == '{' or ch == '[':
            stack.append(ch)
        # If the character is a closing bracket, check for a matching opening bracket
        if ch == ')' or ch == '}' or ch == ']':
            # If the stack is empty, the expression is invalid
            if not stack:
                return False
            # Pop the top element from the stack
            top = stack.pop()
            # Check if the popped bracket matches the current closing bracket
            if (top == '(' and ch != ')') or (top == '{' and ch != '}' or (top == '[' and ch != ']')):
                return False
    # If the stack is empty, the expression is valid
    return not stack


if __name__ == "__main__":
    pass
