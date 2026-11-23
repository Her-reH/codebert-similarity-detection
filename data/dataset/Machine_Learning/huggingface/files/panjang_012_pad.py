from collections import Counter
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
import sys
from sklearn.model_selection import train_test_split
import pandas as pd
from sklearn.linear_model import LogisticRegression


def swap_List(newList):
    size = len(newList)
    # Swap the first and last elements
    newList[size - 1], newList[0] = newList[0], newList[size - 1]
    return newList

import math

def find_Index(n):
    power = math.pow(10, (n - 1))
    product = 2 * power
    square_root = math.sqrt(product)
    return round(square_root)

def greater_specificnum(list, num):
    # Check if all elements in the list are greater than or equal to the specified number
    result = True
    for x in list:
        if x < num:
            result = False
            break
    return result

def cube_Sum(n):
    total = 0
    sequence = range(n)
    
    for index in sequence:
        term = 2 * index + 1
        cube = term * term * term
        total += cube
    
    return total

def multiply_list(items):
    multiplication_result = 1
    
    # Iterate through each item in the list
    for item in items:
        multiplication_result *= item
        
    return multiplication_result

def multiples_of_num(m, n):
    start = n
    end = (m + 1) * n
    step = n
    multiples_of_num = list(range(start, end, step))
    return multiples_of_num

from copy import deepcopy

def colon_tuplex(tuplex, m, n):
    tuplex_colon = deepcopy(tuplex)
    tuplex_colon[m] = tuplex_colon[m] + [n]
    return tuplex_colon

def flip_char(ch):
    return '1' if ch == '0' else '0'

def count_flips_with_start(str, start_char):
    flips = 0
    current = start_char
    for char in str:
        if char != current:
            flips += 1
        current = flip_char(current)
    return flips

def min_flips_for_alternate(str):
    flips_start_0 = count_flips_with_start(str, '0')
    flips_start_1 = count_flips_with_start(str, '1')
    return min(flips_start_0, flips_start_1)

def find_lists(Input):
    if not isinstance(Input, list):
        return len(Input)
    else:
        return 1

def find_first_duplicate(nums):
    no_duplicate = -1
    num_set = set()

    for index, value in enumerate(nums):
        if value in num_set:
            return value
        num_set.add(value)

    return no_duplicate

def remove_datatype(test_tuple, data_type):
    # Initialize an empty list to store filtered elements
    res = []
    
    # Iterate through each element in the tuple
    for ele in test_tuple:
        # Check if the element is not of the specified data type
        if not isinstance(ele, data_type):
            # Append the element to the filtered list
            res.append(ele)
    
    # Return the filtered elements as a list
    return res

def mul_list(nums1, nums2):
    # Use map to multiply corresponding elements
    multiplied = map(lambda x, y: x * y, nums1, nums2)
    # Convert the map object to a list
    return list(multiplied)

def rombus_perimeter(side_length):
    # Calculate the perimeter of a rhombus
    result = side_length * 4
    return result

def increment_numerics(test_list, K):
    # Initialize an empty list to store the result
    res = []
    
    # Iterate through each element in the input list
    for ele in test_list:
        # Check if the element is a numeric string
        if ele.isdigit():
            # Convert to integer, add K, and convert back to string
            updated_ele = str(int(ele) + K)
            # Append the updated element to the result list
            res.append(updated_ele)
        else:
            # Append the original element if it's not numeric
            res.append(ele)
    
    # Return the final result list
    return res

def swap_numbers(a, b):
    # Swap the values of a and b by reordering the statements
    b, a = a, b
    return (a, b)

def last_Two_Digits(N):
    if N < 10:
        fac = 1
        for i in range(1, N + 1):
            fac = (fac * i) % 100
        return fac
    return

import heapq as hq

def heap_sort(iterable):
    sorted_list = []
    heap = []
    
    # Push all elements into the heap
    for element in iterable:
        hq.heappush(heap, element)
    
    # Pop elements from the heap to get sorted order
    while heap:
        sorted_list.append(hq.heappop(heap))
    
    return sorted_list

def find_remainder(dividend: int, divisor: int) -> int | None:
    """
    Find the remainder of dividing two numbers.

    Parameters:
    dividend (int): The number to be divided.
    divisor (int): The number to divide by.

    Returns:
    int | None: The remainder of the division, or None if divisor is zero.
    """
    # Handle edge case: divisor is zero (division by zero is undefined)
    if divisor == 0:
        print("Error: Division by zero is not allowed.")
        return None

    # Calculate and return the remainder using the modulo operator
    return dividend % divisor

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        (10, 3),  # Normal case
        (15, 5),  # Dividend is a multiple of divisor
        (7, 0),   # Division by zero
        (0, 5),   # Dividend is zero
        (-10, 3), # Negative dividend
        (10, -3), # Negative divisor
        (-10, -3) # Both dividend and divisor are negative
    ]

    for dividend, divisor in test_cases:
        result = find_remainder(dividend, divisor)
        print(f"Dividend: {dividend}, Divisor: {divisor}")
        print(f"Remainder: {result}")
        print("---")

def harmonic_sum(n: int) -> float:
    """
    Calculate the harmonic sum of n-1.

    The harmonic sum is defined as: 1/1 + 1/2 + 1/3 + ... + 1/(n-1).

    Parameters:
    n (int): The upper limit for the harmonic sum (exclusive).

    Returns:
    float: The harmonic sum of n-1. Returns 0 if n <= 1.
    """
    # Handle edge case: if n <= 1, the harmonic sum is 0
    if n <= 1:
        return 0.0

    # Initialize the sum to 0
    total_sum = 0.0

    # Iterate from 1 to n-1 and add the reciprocal of each number to the sum
    for i in range(1, n):
        total_sum += 1.0 / i

    return total_sum

# Test cases to verify the function
if __name__ == "__main__":
    # Test case 1: n = 1 (edge case)
    print(f"Harmonic sum for n=1: {harmonic_sum(1)}")  # Expected: 0.0

    # Test case 2: n = 2
    print(f"Harmonic sum for n=2: {harmonic_sum(2)}")  # Expected: 1.0

    # Test case 3: n = 5
    print(f"Harmonic sum for n=5: {harmonic_sum(5)}")  # Expected: 1 + 1/2 + 1/3 + 1/4 ≈ 2.0833

    # Test case 4: n = 10
    print(f"Harmonic sum for n=10: {harmonic_sum(10)}")  # Expected: 1 + 1/2 + ... + 1/9 ≈ 2.828968

def remove_leading_zeroes(ip: str) -> str:
    """
    Remove leading zeroes from each octet of an IPv4 address.

    Parameters:
    ip (str): The input IPv4 address as a string.

    Returns:
    str: The IP address with leading zeroes removed from each octet.
    """
    # Split the IP address into its octets
    octets = ip.split('.')
    
    # Remove leading zeroes from each octet
    cleaned_octets = [str(int(octet)) for octet in octets]
    
    # Join the cleaned octets back into a valid IP address
    cleaned_ip = '.'.join(cleaned_octets)
    
    return cleaned_ip

# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        "192.168.001.001",  # Normal case with leading zeroes
        "10.010.100.001",   # Multiple leading zeroes
        "255.255.255.255",  # No leading zeroes
        "0.0.0.0",          # All zeroes
        "001.002.003.004",  # All octets with leading zeroes
        "123.045.067.089",  # Mixed leading zeroes
    ]

    for test in test_cases:
        result = remove_leading_zeroes(test)
        print(f"Input: {test}")
        print(f"Cleaned IP: {result}")
        print("---")


if __name__ == "__main__":
    pass
