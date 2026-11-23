import joblib
from sklearn.ensemble import RandomForestClassifier
import json
from sklearn.neighbors import KNeighborsClassifier
import sys
import matplotlib.pyplot as plt
from collections import Counter
from sklearn.model_selection import train_test_split


import bisect

def find_insertion_index(sorted_list, value):
    left, right = 0, len(sorted_list)
    while left < right:
        mid = (left + right) // 2
        if sorted_list[mid] > value:
            right = mid
        else:
            left = mid + 1
    return left

def lcm(a, b):
    z = max(a, b)
    while True:
        if z % a == 0 and z % b == 0:
            return z
        z += 1

def find_min_details(lst):
    min_len = float('inf')
    min_item = None
    for item in lst:
        if len(item) < min_len:
            min_len = len(item)
            min_item = item
    return min_len, min_item

def extract_column(list1, n):
    result = []
    for i in list1:
        result.append(i.pop(n))
    return result

def find_max_length(words):
    max_length = 0
    for word in words:
        current_length = len(word)
        if current_length > max_length:
            max_length = current_length
    return max_length

import math

def calculate_sum(n):
    total = 0
    for i in range(1, int(math.sqrt(n)) + 1):
        if n % i == 0:
            if n // i == i:
                total += i
            else:
                total += i
                total += n // i
    total -= n
    return total

def is_abundant(n):
    return calculate_sum(n) > n

def multiply_indices(tuple1, tuple2):
    result = []
    for i in range(len(tuple1)):
        inner_tuple = []
        for j in range(len(tuple1[i])):
            inner_tuple.append(tuple1[i][j] * tuple2[i][j])
        result.append(tuple(inner_tuple))
    return tuple(result)

def convert_tuple_to_string(tup):
    result = ""
    for item in tup:
        result += item
    return result

def sort_list_last(tuples):
    def get_last_element(item):
        return item[-1]
    return sorted(tuples, key=get_last_element)

import cmath

def convert_to_polar(complex_num):
    """
    Convert a complex number to its polar form.
    :param complex_num: The complex number to convert
    :return: The polar form of the complex number
    """
    if isinstance(complex_num, complex):
        magnitude = abs(complex_num)
        phase = cmath.phase(complex_num)
        return (magnitude, phase)
    else:
        raise ValueError("Input must be a complex number.")

def odd_bit_set_number(n):
    result = 0
    position = 0
    num = n
    while num > 0:
        if position % 2 == 0:
            result = result | (1 << position)
        position += 1
        num = num >> 1
    return n | result

import re

def find_pattern(input_text):
    """
    Check if the input text matches the pattern of lowercase letters separated by an underscore.
    :param input_text: The text to be checked
    :return: A message indicating whether a match was found
    """
    pattern = r'^[a-z]+_[a-z]+$'
    if re.match(pattern, input_text):
        return 'Match found!'
    else:
        return 'No match!'

import re

def find_substring_occurrence(text, pattern):
    matches = re.finditer(pattern, text)
    for match in matches:
        start = match.start()
        end = match.end()
        return (text[start:end], start, end)

import math

def find_first_set_bit_position(num):
    if num == 0:
        return 0
    return int(math.log2(num & -num)) + 1

def find_missing(arr, N):
    left = 0
    right = N - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] != mid + 1:
            if mid == 0 or arr[mid - 1] == mid:
                return mid + 1
            else:
                right = mid - 1
        else:
            left = mid + 1
    return -1

import collections as ct

def combine_dicts(d1, d2, d3):
    result = {}
    for d in [d1, d2, d3]:
        result.update(d)
    return result

def divisible_numbers(nums, m, n):
    result = []
    for num in nums:
        if num % m == 0 and num % n == 0:
            result.append(num)
    return result


if __name__ == "__main__":
    pass
