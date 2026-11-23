from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
import joblib
from pathlib import Path
import numpy as np
import math
from collections import Counter
import random


def check_tuple_length(data, size):
    is_equal = 1
    for item in data:
        if len(item) != size:
            is_equal = 0
            break
    return is_equal

def validate_tuple_length(data, size):
    if check_tuple_length(data, size) == 1:
        return ("All tuples have same length")
    else:
        return ("All tuples do not have same length")

def total_sum(input_list):
    result = sum(map(sum, input_list))
    return result

def get_unique_elements(input_dict):
    unique_elements = list(sorted({item for values in input_dict.values() for item in values}))
    return unique_elements

def find_reverse_pairs(input_list):
    count = sum([1 for i in range(0, len(input_list)) for j in range(i, len(
        input_list)) if input_list[j] == str(''.join(list(reversed(input_list[i]))))])
    return str(count)

def organize_mixed_elements(elements):
    integer_section = sorted([item for item in elements if type(item) is int])
    string_section = sorted([item for item in elements if type(item) is str])
    return integer_section + string_section

import math

def round_up_number(value, decimal_places):
    multiplier = 10**-decimal_places
    return round(math.ceil(value / multiplier) * multiplier, decimal_places)

def verify_sequence(elements, length):
    flag = 0
    for index in range(1, length):
        if (elements[index] - elements[index - 1] > 0 and flag == 1):
            return False
        if (elements[index] - elements[index] < 0):
            flag = 1
    return True

def swap_elements(input_list):  
    length = len(input_list)  
    first_element = input_list[0]  
    input_list[0] = input_list[length - 1]  
    input_list[length - 1] = first_element  
    return input_list

def has_overlap(sequence1, sequence2):  
    length1 = 0  
    length2 = 0  
    for item in sequence1:  
        length1 += 1  
    for item in sequence2:  
        length2 += 1  
    for i in range(0, length1):  
        for j in range(0, length2):  
            if(sequence1[i] == sequence2[j]):  
                return True  
    return False

def find_parabola_focus(coeff_a, coeff_b, coeff_c):
    focus_point = ((-coeff_b / (2 * coeff_a)), ((4 * coeff_a * coeff_c - coeff_b ** 2 + 1) / (4 * coeff_a)))
    return focus_point

import re

def verify_substring(text, pattern):
    if (pattern in text):
        regex_pattern = "\A" + pattern
        match = re.search(regex_pattern, text)
        if match:
            return ("Text begins with the specified substring")
        else:
            return ("Text does not begin with the specified substring")
    else:
        return ("The provided pattern is not a substring of the text")

from array import array

def count_positives(numbers):
    total = len(numbers)
    positive = 0
    for num in numbers:
        if num > 0:
            positive += 1
    return round(positive / total, 2)

def count_numbers(elements):
    total = 0
    for item in elements:
        if isinstance(item, int):
            total += 1
    return total

import math

def surface_area_tetrahedron(edge_length):
    surface_area = math.sqrt(3) * (edge_length ** 2)
    return surface_area

def find_most_frequent(elements):
    highest_count = 0
    most_frequent_element = elements[0]
    for element in elements:
        frequency = elements.count(element)
        if frequency > highest_count:
            highest_count = frequency
            most_frequent_element = element
    return most_frequent_element


if __name__ == "__main__":
    pass
