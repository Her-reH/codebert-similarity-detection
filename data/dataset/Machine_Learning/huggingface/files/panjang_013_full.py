import sys
from sklearn.neighbors import KNeighborsClassifier
import random
import math
from collections import Counter
import json
import matplotlib.pyplot as plt
import joblib


def remove_none_values(input_dict):
    input_dict = {k: v for (k, v) in input_dict.items() if v is not None}
    return input_dict

def calculate_Divisor(a, b):  
    if (a == b):  
        return b  
    return 2

def convert_camel_to_snake(input_text):
        import re
        modified_text = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', input_text)
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', modified_text).lower()

import math

def calculate_min_operations(x, y):
    if (x > y):
        swap(x, y)
    y = y // math.gcd(x, y)
    return y - 1

def minimum_path_sum(matrix):

    dp = [None] * len(matrix)

    last_row = len(matrix) - 1

    for idx in range(len(matrix[last_row])):

        dp[idx] = matrix[last_row][idx]

    for row in range(len(matrix) - 2, -1, -1):

        for col in range(len(matrix[row])):

            dp[col] = matrix[row][col] + min(dp[col], dp[col + 1])

    return dp[0]

def find_Min_Squares(num):
    if num <= 3:
        return num
    result = num
    for i in range(1, num + 1):
        square = i * i
        if square > num:
            break
        else:
            result = min(result, 1 + find_Min_Squares(num - square))
    return result

import math

def calculate_sphere_surface(radius):
    area = 4 * math.pi * radius * radius
    return area

def count_unique_subsets(input_list):
    unique_count = len(list(set(tuple(sorted(element)) for element in input_list)))
    return unique_count

import re

def modify_date_format(date_string):
    return re.sub(r'(\d{4})-(\d{1,2})-(\d{1,2})', '\\3-\\2-\\1', date_string)

def filter_items(original_list, items_to_remove):
    filtered_list = [item for item in original_list if item not in items_to_remove]
    return filtered_list

def combination(total, select):
    if (select > total / 2):
        select = total - select
    result = 1
    for j in range(1, select + 1):
        result *= (total - select + j)
        result /= j
    return result

def binomial_chance(total, success, probability):
    return (combination(total, success) * pow(probability, success) * pow(1 - probability, total - success))


if __name__ == "__main__":
    pass
