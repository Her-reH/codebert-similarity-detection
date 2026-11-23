from collections import Counter
import os
import math
import sys
import pandas as pd
from sklearn.pipeline import Pipeline
import json
from sklearn.neighbors import KNeighborsClassifier


from itertools import groupby

def extract_elements(numbers, n):
    result = []
    for key, group in groupby(numbers):
        if len(list(group)) == n:
            result.append(key)
    return result

def calculate_total(nums):
    """
    Calculate the sum of the maximum and minimum values in a list.
    :param nums: The list of numbers
    :return: The sum of the maximum and minimum values
    """
    maximum = nums[0]
    minimum = nums[0]
    for num in nums:
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num
    return maximum + minimum

def filter_tuples_by_divisibility(test_list, K):
    result = []
    for sub in test_list:
        divisible = True
        for ele in sub:
            if ele % K != 0:
                divisible = False
                break
        if divisible:
            result.append(sub)
    return str(result)

def odd_position(nums):
    for i in range(len(nums)):
        if nums[i] % 2 != i % 2:
            return False
    return True

def count_ways(n):
    A = [0] * (n + 1)
    B = [0] * (n + 1)
    A[0], B[1] = 1, 1
    i = 2
    while i <= n:
        A[i] = A[i - 2] + 2 * B[i - 1]
        B[i] = A[i - 1] + B[i - 2]
        i += 1
    return A[n]

def subtract_lists(list1, list2):
    result = []
    for i in range(len(list1)):
        result.append(list1[i] - list2[i])
    return result

def check(string):
    vowels = "AEIOUaeiou"
    count = 0
    for char in string:
        if char in vowels:
            count += 1
            if count >= 5:
                return 'accepted'
    return 'not accepted'

def rotate_right(list1, m, n):
    """
    Rotate the list to the right by m elements and exclude the last n elements.
    :param list1: The list to rotate
    :param m: Number of elements to rotate to the right
    :param n: Number of elements to exclude from the end
    :return: The rotated list
    """
    rotated_part = list1[-m:]
    remaining_part = list1[:-n]
    return rotated_part + remaining_part

def count_Char(s, char):
    count = 0
    length = len(s)
    for i in range(length):
        if s[i] == char:
            count += 1
    n = 10
    reps = n // length
    count *= reps
    remainder = n % length
    i = 0
    while i < remainder:
        if s[i] == char:
            count += 1
        i += 1
    return count

def filter_even_elements(test_tuple, is_even):
    result = tuple()
    for element in test_tuple:
        if isinstance(element, tuple):
            result += (filter_even_elements(element, is_even),)
        else:
            if is_even(element):
                result += (element,)
    return result

def extract_even_numbers(test_tuple):
    return filter_even_elements(test_tuple, lambda x: x % 2 == 0)

import re

def find_p_words(word_list):
    for word in word_list:
        match = re.search(r"(P\w+)\W(P\w+)", word)
        if match:
            return match.groups()


if __name__ == "__main__":
    pass
