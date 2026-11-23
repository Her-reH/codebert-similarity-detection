from sklearn.neighbors import KNeighborsClassifier
import sys
import joblib
from collections import Counter
import json
import random
import matplotlib.pyplot as plt
import math


def drop_empty(dict1):
    dict1 = {key:value for (key, value) in dict1.items() if value is not None}
    return dict1

def find_Divisor(x, y):  
    if (x == y):  
        return y  
    return 2

def camel_to_snake(text):
    import re
    str1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', text)
    return re.sub('([a-z0-9])([A-Z])', r'\1_\2', str1).lower()

import math

def min_Operations(A, B):
    if (A > B):
        swap(A, B)
    B = B // math.gcd(A, B)
    return B - 1

def min_sum_path(A): 
    memo = [None] * len(A) 
    n = len(A) - 1
    for i in range(len(A[n])): 
        memo[i] = A[n][i] 
    for i in range(len(A) - 2, -1,-1): 
        for j in range( len(A[i])): 
            memo[j] = A[i][j] + min(memo[j], 
                                    memo[j + 1]) 
    return memo[0]

def get_Min_Squares(n):
    if n <= 3:
        return n
    res = n
    for x in range(1, n + 1):
        temp = x * x
        if temp > n:
            break
        else:
            res = min(res, 1 + get_Min_Squares(n - temp))
    return res

import math

def surfacearea_sphere(r):
    surfacearea = 4 * math.pi * r * r
    return surfacearea

def extract_freq(test_list):
    res = len(list(set(tuple(sorted(sub)) for sub in test_list)))
    return (res)

import re

def change_date_format(dt):
    return re.sub(r'(\d{4})-(\d{1,2})-(\d{1,2})', '\\3-\\2-\\1', dt)

def remove_elements(list1, list2):
    result = [x for x in list1 if x not in list2]
    return result

def nCr(n, r): 
    if (r > n / 2): 
        r = n - r 
    answer = 1 
    for i in range(1, r + 1): 
        answer *= (n - r + i) 
        answer /= i 
    return answer 

def binomial_probability(n, k, p): 
    return (nCr(n, k) * pow(p, k) * pow(1 - p, n - k))

def count_set_bits(n: int) -> int:
    """
    Count the number of set bits (1s) in the binary representation of a given integer.

    Parameters:
    n (int): The integer whose set bits are to be counted.

    Returns:
    int: The number of set bits in the binary representation of n.
    """
    # Handle negative numbers (optional, depending on requirements)
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")

    count = 0
    while n:
        # Increment count if the least significant bit is 1
        count += n & 1
        # Right shift n to check the next bit
        n >>= 1
    return count

# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        0,          # Binary: 0, Set bits: 0
        1,          # Binary: 1, Set bits: 1
        5,          # Binary: 101, Set bits: 2
        10,         # Binary: 1010, Set bits: 2
        255,        # Binary: 11111111, Set bits: 8
        1023,       # Binary: 1111111111, Set bits: 10
        -1          # Edge case: Negative number (raises ValueError)
    ]

    for num in test_cases:
        try:
            result = count_set_bits(num)
            print(f"Number: {num}, Binary: {bin(num)}, Set bits: {result}")
        except ValueError as e:
            print(f"Number: {num}, Error: {e}")

def sum_of_digits(num_str):
    """Helper function to calculate the sum of digits of a given string representation of a number."""
    return sum(int(digit) for digit in num_str)

def max_digit_sum_split(number):
    """
    Function to divide a number into two parts such that the sum of the digits of both parts is maximized.
    
    :param number: An integer number to be split
    :return: The maximum sum of digits from both parts
    """
    # Convert the number to a string to facilitate splitting
    num_str = str(number)
    max_sum = 0  # Initialize variable to track the maximum sum of digits
    
    # Iterate through possible split points in the number (from 1 to len(num_str)-1)
    for i in range(1, len(num_str)):
        # Split the number into two parts
        part1 = num_str[:i]
        part2 = num_str[i:]
        
        # Calculate the sum of digits for both parts
        sum1 = sum_of_digits(part1)
        sum2 = sum_of_digits(part2)
        
        # Update max_sum if the current split yields a higher sum of digits
        current_sum = sum1 + sum2
        if current_sum > max_sum:
            max_sum = current_sum
    
    return max_sum  # Return the maximum digit sum found

def main():
    # Example usage of the function
    number = 1234
    result = max_digit_sum_split(number)
    print(f"The maximum sum of digits when splitting {number} is: {result}")

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
