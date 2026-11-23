import pandas as pd
import random
import json
from sklearn.ensemble import RandomForestClassifier
import math
import matplotlib.pyplot as plt
import joblib
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from collections import Counter
import os


def find_unique_numbers(numbers):
    """
    Find unique numbers in a list that appear only once.
    :param numbers: List of integers
    :return: List of unique numbers
    """
    unique_nums = []
    num_count = {}
    
    # Count occurrences of each number
    for num in numbers:
        if num in num_count:
            num_count[num] += 1
        else:
            num_count[num] = 1
    
    # Collect numbers that appear only once
    for num, count in num_count.items():
        if count == 1:
            unique_nums.append(num)
    
    return unique_nums

def find_min_divisor(num):
    """
    Find the smallest divisor of a number greater than 1.
    :param num: The number to find the smallest divisor for
    :return: The smallest divisor of num
    """
    if num <= 1:
        return num  # Edge case for numbers less than or equal to 1
    
    # Check divisibility starting from 2 up to the square root of num
    for divisor in range(2, int(num**0.5) + 1):
        if num % divisor == 0:
            return divisor
    
    # If no divisor found, the number itself is the smallest divisor
    return num

def count_char_position(input_str):
    """
    Counts the number of characters in the string where the character's position 
    matches its alphabetical index (case-insensitive).
    :param input_str: The input string to analyze
    :return: The count of matching characters
    """
    return sum(1 for idx, char in enumerate(input_str) if idx == ord(char.lower()) - ord('a'))

import math

def fourth_Power_Sum(n):
    """
    Calculate the sum of the fourth powers of the first n natural numbers using a mathematical formula.
    :param n: The number of terms to include in the sum
    :return: The sum of the fourth powers
    """
    # Using the formula for the sum of fourth powers: n(n+1)(2n+1)(3n^2 + 3n - 1) / 30
    return n * (n + 1) * (2 * n + 1) * (3 * n**2 + 3 * n - 1) // 30

from collections import defaultdict

def count_occurrences(input_list):
    occurrence_map = defaultdict(int)
    for item in input_list:
        sorted_item = tuple(sorted(item))
        occurrence_map[sorted_item] += 1
    return dict(occurrence_map)

def validate_string(input_str):
    """
    Check if the input string contains both letters and digits.
    :param input_str: The string to validate
    :return: True if the string contains both letters and digits, otherwise False
    """
    has_letter = any(char.isalpha() for char in input_str)
    has_digit = any(char.isdigit() for char in input_str)
    return has_letter and has_digit

def reverse_string_list(stringlist):
    """
    Reverse each string in a list of strings using a different approach.
    :param stringlist: List of strings to reverse
    :return: List of reversed strings
    """
    reversed_list = []
    for s in stringlist:
        reversed_str = ""
        for i in range(len(s) - 1, -1, -1):
            reversed_str += s[i]
        reversed_list.append(reversed_str)
    return reversed_list

import re

keyword = 'cat'
string = 'The quick brown cat jumps over the lazy dog.'

def search_for_literals(string, keyword):
    match_result = re.search(keyword, string)
    if match_result:
        start_index = match_result.start()
        end_index = match_result.end()
        return (match_result.re.pattern, start_index, end_index)
    return None

def concatenate_nested(test_tup1, test_tup2):
    """
    Concatenates two tuples by iterating through their elements.
    :param test_tup1: The first tuple
    :param test_tup2: The second tuple
    :return: A new tuple containing elements from both tuples
    """
    result = []
    for item in test_tup1:
        result.append(item)
    for item in test_tup2:
        result.append(item)
    return tuple(result)


if __name__ == "__main__":
    pass
