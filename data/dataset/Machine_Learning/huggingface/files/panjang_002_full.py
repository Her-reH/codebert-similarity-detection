from collections import Counter
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
import sys
import os


import re

def strip_extra_spaces(input_text):
    return re.sub(' +', ' ', input_text)

from operator import itemgetter

def sort_by_inner_index(collection, position):
    sorted_collection = sorted(collection, key=itemgetter(position))
    return sorted_collection

def find_longest_even_word(sentence):  
    length = len(sentence)  
    index = 0  
    current_length = 0  
    max_length = 0  
    start = -1  
    while (index < length):  
        if (sentence[index] == ' '):  
            if (current_length % 2 == 0):  
                if (max_length < current_length):  
                    max_length = current_length  
                    start = index - current_length  
            current_length = 0  
        else:  
            current_length += 1  
        index += 1  
    if (current_length % 2 == 0):  
        if (max_length < current_length):  
            max_length = current_length  
            start = index - current_length  
    if (start == -1):  
        return "-1"  
    return sentence[start: start + max_length]

def calculate_triangle_perimeter(side1, side2, side3):
    total_perimeter = side1 + side2 + side3
    return total_perimeter

import re

def abbreviate_street(address):
    return re.sub('Road$', 'Rd.', address)

from array import array

def count_negatives(numbers):
    total = len(numbers)
    negative_total = 0
    for num in numbers:
        if num < 0:
            negative_total += 1
    return round(negative_total / total, 2)

def maximum_sum_of_three_consecutive_elements(array, length): 
    cumulative_sum = [0 for index in range(length)] 
    if length >= 1: 
        cumulative_sum[0] = array[0] 
    if length >= 2: 
        cumulative_sum[1] = array[0] + array[1] 
    if length > 2: 
        cumulative_sum[2] = max(cumulative_sum[1], max(array[1] + array[2], array[0] + array[2])) 
    for j in range(3, length): 
        cumulative_sum[j] = max(max(cumulative_sum[j-1], cumulative_sum[j-2] + array[j]), array[j] + array[j-1] + cumulative_sum[j-3]) 
    return cumulative_sum[length-1]

def calculate_cuboid_surface(length, width, height):
    surface_area = 2 * (length * width + length * height + width * height)
    return surface_area

def calculate_cube_total(count):  
    total = 0  
    for j in range(1, count + 1):  
        total += (2 * j) * (2 * j) * (2 * j)  
    return total

from collections import defaultdict

def group_dict_items(items):
    grouped_dict = defaultdict(list)
    for key, value in items:
        grouped_dict[key].append(value)
    return grouped_dict


if __name__ == "__main__":
    pass
