from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
import json
import matplotlib.pyplot as plt
import random
import pandas as pd
from collections import Counter
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import math
import sys


def Count_Vowels(text, vowel_set):
    count = 0
    for char in text:
        if char in vowel_set:
            count += 1
    return count

def consecutive_duplicates(nums):
    result = []
    for num in nums:
        if not result or num != result[-1]:
            result.append(num)
    return result

def count_even_pairs(arr, size):
    """
    Count the number of pairs in the array where the XOR of the pair is even.
    :param arr: The input array
    :param size: The size of the array
    :return: The count of even pairs
    """
    count = 0
    i = 0
    while i < size:
        j = i + 1
        while j < size:
            if (arr[i] ^ arr[j]) % 2 == 0:
                count += 1
            j += 1
        i += 1
    return count

def even_bit_set_number(n):
    result = 0
    position = 0
    num = n
    while num > 0:
        if position % 2 == 1:
            result = result | (1 << position)
        position += 1
        num = num >> 1
    return n | result

def calculate_perimeter(base, height):
    """
    Calculate the perimeter of a parallelogram.
    :param base: The base length of the parallelogram
    :param height: The height of the parallelogram
    :return: The perimeter of the parallelogram
    """
    return (base + height) * 2

def calculate_perimeter(length, width):
    """
    Calculate the perimeter of a rectangle.
    :param length: The length of the rectangle
    :param width: The width of the rectangle
    :return: The perimeter of the rectangle
    """
    perimeter = 0
    perimeter += length * 2
    perimeter += width * 2
    return perimeter

def count_Odd_Pairs(arr, size):
    odd_count = 0
    i = 0
    while i < size:
        j = i + 1
        while j < size:
            if (arr[i] ^ arr[j]) % 2 != 0:
                odd_count += 1
            j += 1
        i += 1
    return odd_count

def jacobsthal(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        prev1, prev2 = 1, 0
        for _ in range(2, n + 1):
            current = prev1 + 2 * prev2
            prev2, prev1 = prev1, current
        return prev1

def count_Rotations(s):
    concatenated = s + s
    length = len(s)
    i = 1
    while i <= length:
        substring = concatenated[i:i+length]
        if s == substring:
            return i
        i += 1
    return length

def subtract_tuples(tuple1, tuple2):
    result = []
    for t1, t2 in zip(tuple1, tuple2):
        sub_tuple = tuple(a - b for a, b in zip(t1, t2))
        result.append(sub_tuple)
    return tuple(result)

def max_uppercase_sequence(s):
    max_count = 0
    current_count = 0
    for char in s:
        if char.isupper():
            current_count += 1
        else:
            if current_count > max_count:
                max_count = current_count
            current_count = 0
    return max(max_count, current_count)

def calculate_electricity_bill(units):
    if units < 50:
        base_amount = units * 2.60
        additional_charge = 25
    elif 50 <= units <= 100:
        base_amount = 130 + (units - 50) * 3.25
        additional_charge = 35
    elif 101 <= units <= 200:
        base_amount = 130 + 162.50 + (units - 100) * 5.26
        additional_charge = 45
    else:
        base_amount = 130 + 162.50 + 526 + (units - 200) * 8.45
        additional_charge = 75
    
    total_bill = base_amount + additional_charge
    return total_bill

def create_empty_list(length):
    result = []
    for i in range(length):
        result.append({})
    return result

def pancake_sort(arr):
    n = len(arr)
    for size in range(n, 1, -1):
        max_idx = arr[:size].index(max(arr[:size]))
        if max_idx != size - 1:
            arr = arr[:max_idx+1][::-1] + arr[max_idx+1:]
            arr = arr[:size][::-1] + arr[size:]
    return arr


if __name__ == "__main__":
    pass
