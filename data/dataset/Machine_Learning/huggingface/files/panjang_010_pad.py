from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
import json
from pathlib import Path
from sklearn.preprocessing import StandardScaler
import os
import joblib
from sklearn.model_selection import train_test_split
import random
import sys


def binomial_coeffi(n, k):
    if (k == 0 or k == n):
        return 1
    return (binomial_coeffi(n - 1, k - 1) 
            + binomial_coeffi(n - 1, k))

def rencontres_number(n, m):
    if (n == 0 and m == 0):
        return 1
    if (n == 1 and m == 0):
        return 0
    if (m == 0):
        return ((n - 1) * (rencontres_number(n - 1, 0) 
                + rencontres_number(n - 2, 0)))
    return (binomial_coeffi(n, m) * rencontres_number(n - m, 0))

def set_to_tuple(s):
    t = tuple(sorted(s))
    return (t)

import math as mt

def get_Position(a, n, m):
    for i in range(n):
        a[i] = (a[i] // m + (a[i] % m != 0))
    result, maxx = -1, -1
    for i in range(n - 1, -1, -1):
        if (maxx < a[i]):
            maxx = a[i]
            result = i
    return result + 1

def set_left_most_unset_bit(n): 
    if not (n & (n + 1)): 
        return n 
    pos, temp, count = 0, n, 0 
    while temp: 
        if not (temp & 1): 
            pos = count      
        count += 1; temp>>=1
    return (n | (1 << (pos)))

import math

def divSum(n):
    sum = 1
    i = 2
    while(i * i <= n):
        if (n % i == 0):
            sum = (sum + i + math.floor(n / i))
        i += 1
    return sum

def areEquivalent(num1, num2):
    return divSum(num1) == divSum(num2)

def first_Repeated_Char(str): 
    h = {}
    for ch in str:
        if ch in h: 
            return ch
        else: 
            h[ch] = 0
    return '\0'

def tuple_intersection(test_list1, test_list2):
    res = set([tuple(sorted(ele)) for ele in test_list1]) & set([tuple(sorted(ele)) for ele in test_list2])
    return (res)

def magic_square_test(my_matrix):
    iSize = len(my_matrix[0])
    sum_list = []
    sum_list.extend([sum(lines) for lines in my_matrix])   
    for col in range(iSize):
        sum_list.append(sum(row[col] for row in my_matrix))
    result1 = 0
    for i in range(0, iSize):
        result1 += my_matrix[i][i]
    sum_list.append(result1)      
    result2 = 0
    for i in range(iSize - 1, -1, -1):
        result2 += my_matrix[i][i]
    sum_list.append(result2)
    if len(set(sum_list)) > 1:
        return False
    return True

def maximum_product(nums):
    import heapq
    a, b = heapq.nlargest(3, nums), heapq.nsmallest(2, nums)
    return max(a[0] * a[1] * a[2], a[0] * b[0] * b[1])

def sum_and_average(n: int) -> tuple[int, float]:
    """
    Calculate the sum and average of the first n natural numbers.

    Parameters:
    n (int): The number of natural numbers to consider.

    Returns:
    tuple[int, float]: A tuple containing the sum and average of the first n natural numbers.
                      Returns (0, 0.0) if n is less than or equal to 0.
    """
    # Handle edge case: n is less than or equal to 0
    if n <= 0:
        return 0, 0.0

    # Calculate the sum of the first n natural numbers using the formula: sum = n * (n + 1) / 2
    sum_n = n * (n + 1) // 2

    # Calculate the average by dividing the sum by n
    average = sum_n / n

    return sum_n, average

# Example usage
if __name__ == "__main__":
    test_cases = [
        5,  # Normal case
        0,  # Edge case: n = 0
        -3, # Edge case: negative input
        10, # Larger input
        1   # Smallest positive input
    ]

    for n in test_cases:
        sum_result, avg_result = sum_and_average(n)
        print(f"Input: n = {n}")
        print(f"Sum of first {n} natural numbers: {sum_result}")
        print(f"Average of first {n} natural numbers: {avg_result}")
        print("---")

def find_minimum(num1: int | float, num2: int | float, num3: int | float) -> int | float:
    """
    Find the minimum of three numbers.

    Parameters:
    num1 (int | float): The first number.
    num2 (int | float): The second number.
    num3 (int | float): The third number.

    Returns:
    int | float: The smallest of the three numbers.
    """
    # Compare the three numbers to find the smallest
    if num1 <= num2 and num1 <= num3:
        return num1
    elif num2 <= num1 and num2 <= num3:
        return num2
    else:
        return num3

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        (3, 1, 5),  # Normal case
        (-1, -2, -3),  # Negative numbers
        (0, 0, 0),  # All numbers are the same
        (2.5, 3.7, 1.2),  # Floating-point numbers
        (10, 10, 20),  # Two numbers are the same
    ]

    for test in test_cases:
        result = find_minimum(*test)
        print(f"Input: {test}")
        print(f"Minimum: {result}")
        print("---")


if __name__ == "__main__":
    pass
