import os
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import numpy as np
import sys
from sklearn.linear_model import LogisticRegression
from pathlib import Path
from sklearn.neighbors import KNeighborsClassifier
import joblib
import matplotlib.pyplot as plt


def replace_char(str1, ch, newch):
    str2 = ""
    for char in str1:
        if char == ch:
            str2 += newch
        else:
            str2 += char
    return str2

import math

def geometric_term(a, n, r):
    term = a * (r ** (n - 1))
    return term

def divisible_numbers(nums, m, n):
    result = []
    for num in nums:
        if num % m == 0 or num % n == 0:
            result.append(num)
    return result

def find_longest_list(input_list):
    longest_length = 0
    longest_list = None
    for item in input_list:
        if len(item) > longest_length:
            longest_length = len(item)
            longest_list = item
    return longest_length, longest_list

def max_of_three(a, b, c):
    lnum = a
    if b > lnum:
        lnum = b
    if c > lnum:
        lnum = c
    return lnum

def floor_Min(A, B, N):
    if B - 1 > N:
        x = B - 1
    else:
        x = N
    return (A * x) // B

def calculate_dog_age(human_age):
    if human_age < 0:
        raise ValueError("Age cannot be negative.")
    elif human_age <= 2:
        dog_age = human_age * 10.5
    else:
        dog_age = 21 + (human_age - 2) * 4
    return dog_age

def find_largest_elements(nums, k):
    # Sort the list in descending order
    sorted_nums = sorted(nums, reverse=True)
    # Return the first k elements
    return sorted_nums[:k]

def is_number_greater(array, num):
    sorted_array = sorted(array)
    for value in sorted_array:
        if num <= value:
            return 'No, entered number is less than or equal to those in the array'
    return 'Yes, the entered number is greater than those in the array'

def round_and_sum(list1):
    total = 0
    for num in list1:
        total += round(num)
    return total * len(list1)

def filter_non_empty(tuples):
    """
    Remove empty tuples from a list of tuples.
    :param tuples: The list of tuples to filter
    :return: A list of non-empty tuples
    """
    filtered_tuples = []
    for t in tuples:
        if t:
            filtered_tuples.append(t)
    return filtered_tuples

def is_triangle_isosceles(a, b, c):
    return a == b or b == c or c == a

def count_unique_pairs(arr, n):
    cnt = 0
    i = 0
    while i < n:
        j = i + 1
        while j < n:
            if arr[i] != arr[j]:
                cnt += 1
            j += 1
        i += 1
    return cnt

def check_palindromes(strings):
    return [s for s in strings if s == s[::-1]]

def max_product(arr, n):
    mpis = [arr[i] for i in range(n)]
    for i in range(1, n):
        j = 0
        while j < i:
            if arr[i] > arr[j] and mpis[i] < (mpis[j] * arr[i]):
                mpis[i] = mpis[j] * arr[i]
            j += 1
    return max(mpis)

def word_len(s):
    words = s.split(' ')
    for word in words:
        if len(word) % 2 != 0:
            return False
    return True

from collections import ChainMap

def combine_dicts(d1, d2):
    combined = {}
    for key, value in ChainMap(d1, d2).items():
        combined[key] = value
    return combined

def pack_consecutive_duplicates(list1):
    packed_list = []
    if not list1:
        return packed_list
    current_group = [list1[0]]
    for item in list1[1:]:
        if item == current_group[-1]:
            current_group.append(item)
        else:
            packed_list.append(current_group)
            current_group = [item]
    packed_list.append(current_group)
    return packed_list


if __name__ == "__main__":
    pass
