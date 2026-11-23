import sys
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline


import re

def strip_lowercase_chars(input_string):
    remove_lower = lambda text: re.sub('[a-z]', '', text)
    output = remove_lower(input_string)
    return output

def cube_lateral_area(side_length):
    lateral_area = 4 * (side_length ** 2)
    return lateral_area

def maximum_product_pairs(pairs_list):
    max_result = max([abs(a * b) for a, b in pairs_list])
    return max_result

def find_max_subarray_sum_repeated(arr, size, repeat_count):  
    max_sum = -2147483648  
    current_sum = 0  
    for i in range(size * repeat_count):  
        current_sum = current_sum + arr[i % size]  
        if (max_sum < current_sum):  
            max_sum = current_sum  
        if (current_sum < 0):  
            current_sum = 0  
    return max_sum

def fetch_Element(size, index):
    sequence = [0] * size
    pos = 0
    odd_num = 1
    while (odd_num <= size):
        sequence[pos] = odd_num
        pos += 1
        odd_num += 2
    even_num = 2
    while (even_num <= size):
        sequence[pos] = even_num
        pos += 1
        even_num += 2
    return sequence[index - 1]

import re

def validate_password(password):
    valid = True
    while valid:  
        if (len(password) < 6 or len(password) > 12):
            break
        elif not re.search("[a-z]", password):
            break
        elif not re.search("[0-9]", password):
            break
        elif not re.search("[A-Z]", password):
            break
        elif not re.search("[$#@]", password):
            break
        elif re.search("\s", password):
            break
        else:
            return True
            valid = False
            break

    if valid:
        return False

import heapq as hp

def create_heap(initial_heap):
    hp.heapify(initial_heap)
    return initial_heap

from collections import Counter

def find_most_frequent_char(input_string):
    char_count = Counter(input_string)
    most_frequent = max(char_count, key = char_count.get)
    return most_frequent

def gap_sort(elements):
    reduction_factor = 1.3
    gap_size = len(elements)
    is_swapped = True
    index = 0
    while gap_size > 1 or is_swapped:
        gap_size = int(float(gap_size) / reduction_factor)
        is_swapped = False
        index = 0
        while gap_size + index < len(elements):
            if elements[index] > elements[index + gap_size]:
                elements[index], elements[index + gap_size] = elements[index + gap_size], elements[index]
                is_swapped = True
            index += 1
    return elements


if __name__ == "__main__":
    pass
