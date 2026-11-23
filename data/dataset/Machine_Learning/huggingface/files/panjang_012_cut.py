import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import sys
from collections import Counter
import matplotlib.pyplot as plt
import numpy as np


def swap_List(lst):
    """
    Swap the first and last elements of a list using slicing.
    :param lst: The input list
    :return: The list with the first and last elements swapped
    """
    if len(lst) <= 1:
        return lst
    return [lst[-1]] + lst[1:-1] + [lst[0]]

import math

def find_Index(n):
    """
    Find the index using a logarithmic approach.
    :param n: The input number
    :return: The rounded index value
    """
    if n == 1:
        return 1
    log_value = (n - 1) * math.log(10) + math.log(2)
    x = math.exp(log_value / 2)
    return round(x)

def check_all_greater_or_equal(elements, threshold):
    """
    Check if all elements in the list are greater than or equal to the given threshold.
    :param elements: List of numbers to check
    :param threshold: The minimum value to compare against
    :return: True if all elements are >= threshold, False otherwise
    """
    for element in elements:
        if element < threshold:
            return False
    return True

def cube_Sum(n):
    """
    Calculate the sum of cubes of the first n odd numbers using a mathematical formula.
    :param n: The number of odd numbers to consider
    :return: The sum of cubes of the first n odd numbers
    """
    # Sum of cubes of first n odd numbers can be calculated using the formula: n * (2n^2 - 1)
    return n * (2 * n ** 2 - 1)

from functools import reduce

def multiply_list(items):
    """
    Calculate the product of all elements in a list using reduce.
    :param items: List of numbers to multiply
    :return: The product of all elements
    """
    return reduce(lambda x, y: x * y, items)

def multiples_of_num(m, n):
    """
    Generate a list of multiples of n up to m * n.
    :param m: The number of multiples to generate
    :param n: The base number for which multiples are calculated
    :return: A list of multiples of n
    """
    return [n * i for i in range(1, m + 1)]

def modify_tuple_element(tuplex, index, value):
    """
    Modify a tuple by appending a value to a specific element.
    :param tuplex: The original tuple
    :param index: The index of the element to modify
    :param value: The value to append
    :return: A new tuple with the modified element
    """
    # Convert the tuple to a list for mutability
    temp_list = list(tuplex)
    # Append the value to the specified element
    temp_list[index] = list(temp_list[index]) + [value]
    # Convert the list back to a tuple
    return tuple(temp_list)

def flip_bit(bit):
    return '1' if bit == '0' else '0'

def count_flips(s, start_bit):
    flips = 0
    current_bit = start_bit
    for char in s:
        if char != current_bit:
            flips += 1
        current_bit = flip_bit(current_bit)
    return flips

def minimum_flips_to_alternate(s):
    return min(count_flips(s, '0'), count_flips(s, '1'))

def count_lists(data):
    """
    Count the number of lists in the input or return the length of the input if it's not a list.
    :param data: The input to check
    :return: 1 if the input is a list, otherwise the length of the input
    """
    return 1 if type(data) == list else len(data)

def find_first_duplicate(nums):
    """
    Find the first duplicate number in a list using a dictionary for tracking.
    :param nums: List of integers to search for duplicates
    :return: The first duplicate number, or -1 if no duplicates are found
    """
    num_dict = {}
    
    for num in nums:
        if num in num_dict:
            return num
        num_dict[num] = True
    
    return -1


if __name__ == "__main__":
    pass
