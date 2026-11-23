import sys
from collections import Counter
from sklearn.ensemble import RandomForestClassifier
import numpy as np
from sklearn.model_selection import train_test_split
import pandas as pd
from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt


def swap_List(newList):
    # Determine the length of the list
    size = len(newList)
    # Store the first element in a temporary variable
    temp = newList[0]
    # Replace the first element with the last element
    newList[0] = newList[size - 1]
    # Replace the last element with the temporary variable
    newList[size - 1] = temp
    # Return the modified list
    return newList

import math

def find_Index(n):
    # Compute the square root of 2 multiplied by 10 raised to the power of (n - 1)
    x = math.sqrt(2 * math.pow(10, (n - 1)))
    # Round the result to the nearest integer and return it
    return round(x)

def greater_specificnum(list, num):
    # Check if every element in the list is greater than or equal to the given number
    greater_specificnum = all(x >= num for x in list)
    # Return the result of the check
    return greater_specificnum

def cube_Sum(n):
    # Initialize the sum variable to store the result
    sum = 0   
    # Iterate through the range from 0 to n-1
    for i in range(0, n): 
        # Calculate the cube of (2i+1) and add it to the sum
        sum += (2*i+1)*(2*i+1)*(2*i+1) 
    # Return the final computed sum
    return sum

def multiply_list(items):
    # Initialize the total product to 1
    tot = 1
    # Iterate through each element in the list
    for x in items:
        # Multiply the current element with the total product
        tot *= x
    # Return the final product
    return tot

def multiples_of_num(m, n):
    # Generate a list of multiples of n up to m * n
    multiples_of_num = list(range(n, (m + 1) * n, n))
    # Return the list of multiples
    return list(multiples_of_num)

from copy import deepcopy

def colon_tuplex(tuplex, m, n):
    # Create a deep copy of the input tuple to avoid modifying the original
    tuplex_colon = deepcopy(tuplex)
    # Append the value 'n' to the list at index 'm' in the copied tuple
    tuplex_colon[m].append(n)
    # Return the modified tuple
    return tuplex_colon

def make_flip(ch): 
    # Returns '1' if the character is '0', otherwise returns '0'
    return '1' if (ch == '0') else '0'

def get_flip_with_starting_charcter(str, expected): 
    # Counts the number of flips needed to make the string alternate
    flip_count = 0
    for i in range(len(str)): 
        # If the current character doesn't match the expected one, increment the flip count
        if (str[i] != expected): 
            flip_count += 1
        # Toggle the expected character for the next iteration
        expected = make_flip(expected) 
    return flip_count 

def min_flip_to_make_string_alternate(str): 
    # Returns the minimum flips required to make the string alternate
    return min(get_flip_with_starting_charcter(str, '0'), get_flip_with_starting_charcter(str, '1'))

def find_lists(Input):
    # Check if the input is a list
    if isinstance(Input, list):
        # Return 1 if it's a list
        return 1
    else:
        # Return the length of the input if it's not a list
        return len(Input)

def find_first_duplicate(nums):
    # Initialize a set to track seen numbers
    num_set = set()
    # Default value if no duplicate is found
    no_duplicate = -1

    # Iterate through the list of numbers
    for i in range(len(nums)):
        # Check if the current number is already in the set
        if nums[i] in num_set:
            # Return the first duplicate found
            return nums[i]
        else:
            # Add the current number to the set
            num_set.add(nums[i])

    # Return -1 if no duplicates are found
    return no_duplicate

def remove_datatype(test_tuple, data_type):
    # Initialize an empty list to store filtered elements
    res = []
    # Iterate through each element in the input tuple
    for ele in test_tuple:
        # Check if the element is not of the specified data type
        if not isinstance(ele, data_type):
            # If not, add it to the result list
            res.append(ele)
    # Return the filtered list as a tuple
    return (res)

def mul_list(nums1, nums2):
    # Multiply corresponding elements from two lists
    result = map(lambda x, y: x * y, nums1, nums2)
    # Convert the result to a list and return it
    return list(result)

def rombus_perimeter(a):
    # Computes the perimeter of a rhombus
    # a: length of one side of the rhombus
    # Returns: the calculated perimeter
    perimeter = 4 * a
    return perimeter

def increment_numerics(test_list, K):
    # This function increments numeric elements in the list by K
    # test_list: input list containing strings
    # K: the value to increment numeric elements by
    res = [str(int(ele) + K) if ele.isdigit() else ele for ele in test_list]
    # Return the modified list
    return res

def swap_numbers(a, b):
    # Temporarily store the value of 'a'
    temp = a
    # Assign the value of 'b' to 'a'
    a = b
    # Assign the stored value of 'a' to 'b'
    b = temp
    # Return the swapped values as a tuple
    return (a, b)

def last_Two_Digits(N):
    # Check if N is less than 10; if not, exit the function
    if (N >= 10): 
        return
    # Initialize the factorial result to 1
    fac = 1
    # Compute the factorial modulo 100
    for i in range(1, N + 1): 
        fac = (fac * i) % 100
    # Return the last two digits of the factorial
    return (fac)

import heapq as hq

def heap_sort(iterable):
    # Initialize an empty list to act as the heap
    h = []
    # Add each element from the iterable to the heap
    for value in iterable:
        hq.heappush(h, value)
    # Extract elements from the heap in sorted order
    return [hq.heappop(h) for i in range(len(h))]


if __name__ == "__main__":
    pass
