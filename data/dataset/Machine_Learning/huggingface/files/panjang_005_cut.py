import pandas as pd
import sys
import json
import numpy as np
import os
from collections import Counter
from sklearn.pipeline import Pipeline
from pathlib import Path


import math

def sum_even_binomial_coefficients(num):
    return (1 << (num - 1))

def verify_subset(collection1, collection2):
    first_element1, first_element2 = collection1[0], collection2[0]
    is_subset = True
    for item in collection2:
        if item not in collection1:
            is_subset = False
    return is_subset

def find_element(sorted_list, target):
    start = 0
    end = len(sorted_list) - 1
    is_found = False
    while start <= end and not is_found:
        middle = (start + end) // 2
        if sorted_list[middle] == target:
            is_found = True
        else:
            if target < sorted_list[middle]:
                end = middle - 1
            else:
                start = middle + 1
    return is_found

import re

def find_largest_number(text):  
    digits = re.findall('\d+', text)  
    digits = map(int, digits)  
    return max(digits)

def locate_first_instance(arr, target):
    (start, end) = (0, len(arr) - 1)
    position = -1
    while start <= end:
        middle = (start + end) // 2
        if target == arr[middle]:
            position = middle
            end = middle - 1
        elif target < arr[middle]:
            end = middle - 1
        else:
            start = middle + 1
    return position

def check_undulating(number):
    if (len(number) <= 2):
        return False
    for index in range(2, len(number)):
        if (number[index - 2] != number[index]):
            return False
    return True

def convert_to_lists(input_list):
    output = list(map(list, input_list))
    return output

def calculate_cubes(numbers):
    cubed_numbers = list(map(lambda y: y ** 3, numbers))
    return cubed_numbers


if __name__ == "__main__":
    pass
