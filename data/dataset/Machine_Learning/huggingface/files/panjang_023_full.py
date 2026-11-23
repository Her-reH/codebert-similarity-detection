import numpy as np
import os
import pandas as pd
import joblib
import sys
import math
from pathlib import Path
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split


def find_square_numbers(start, end):
    square_list = []
    for num in range(start, end + 1):
        k = 1
        while k * k <= num:
            if k * k == num:
                square_list.append(num)
            k = k + 1
        num = num + 1
    return square_list

def calculate_last_digit(X, Y):
    result = 1
    if X == Y:
        return 1
    elif (Y - X) >= 5:
        return 0
    else:
        for num in range(X + 1, Y + 1):
            result = (result * (num % 10)) % 10
        return result % 10

def convert_to_octal(decimal_number):
    octal_number = 0
    place_value = 1
    original_number = decimal_number
    while (decimal_number != 0):
        remainder = decimal_number % 8
        octal_number += remainder * place_value
        place_value = place_value * 10
        decimal_number //= 8
    return octal_number

def convert_string_to_list(text):
    word_list = list(text.split(" "))
    return word_list

def Verify_Equation(x, y, z):
    if (2 * y * y == 9 * x * z):
        return "Yes"
    else:
        return "No"

def find_max_product(numbers):
    length = len(numbers)
    if (length < 2):
        return "No pairs exists"
    first_num = numbers[0]
    second_num = numbers[1]
    for i in range(0, length):
        for j in range(i + 1, length):
            if (numbers[i] * numbers[j] > first_num * second_num):
                first_num = numbers[i]
                second_num = numbers[j]
    return first_num, second_num

def check_armstrong(num):
    total = 0
    digits = 0
    temp_num = num
    while temp_num > 0:
        digits += 1
        temp_num = temp_num // 10
    temp_num = num
    while temp_num > 0:
        remainder = temp_num % 10
        total += (remainder ** digits)
        temp_num //= 10
    if num == total:
        return True
    else:
        return False

def calculate_directrix(x, y, z):
    directrix_value = ((int)(z - ((y * y) + 1) * 4 * x))
    return directrix_value

import re

pattern = '''^(25[0-5]|2[0-4][0-9]|[0-1]?[0-9][0-9]?)\.( 
            25[0-5]|2[0-4][0-9]|[0-1]?[0-9][0-9]?)\.( 
            25[0-5]|2[0-4][0-9]|[0-1]?[0-9][0-9]?)\.( 
            25[0-5]|2[0-4][0-9]|[0-1]?[0-9][0-9]?)$'''

def validate_ip_address(ip): 
    if re.search(pattern, ip): 
        return "Valid IP address" 
    else: 
        return "Invalid IP address"

def calculate_negative_sum(numbers):
    negative_numbers = list(filter(lambda x: x < 0, numbers))
    return sum(negative_numbers)

def sort_dictionary_items(input_dict):
    sorted_dict = {key: input_dict[key] for key in sorted(input_dict.keys(), key = lambda item: item[1] * item[0])}
    return sorted_dict

import re

def find_pattern_in_text(input_text):
    regex_pattern = 'ab{3}?'
    if re.search(regex_pattern, input_text):
        return 'Found a match!'
    else:
        return 'Not matched!'


if __name__ == "__main__":
    pass
