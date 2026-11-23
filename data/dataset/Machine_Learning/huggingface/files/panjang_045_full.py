import os
import matplotlib.pyplot as plt
from collections import Counter
import sys
import json
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.neighbors import KNeighborsClassifier


import itertools

def eliminate_duplicates(sequence):
    list.sort(sequence)
    unique_sequence = list(item for item, _ in itertools.groupby(sequence))
    return unique_sequence

def add_item(sequence, item):
    sequence = [value for entry in sequence for value in (item, entry)]
    return sequence

def convert_to_tuple(input_list):
    result_tuple = tuple(input_list)
    return result_tuple

def Verify_Answer(x, y, z):
    if y == 0:
        return "Yes"
    else:
        return "No"

import math

def check_non_prime(number):
    is_prime = False
    for divisor in range(2, int(math.sqrt(number)) + 1):
        if number % divisor == 0:
            is_prime = True
    return is_prime

def locate_maximum(array, start, end):
    if (end < start):
        return array[0]
    if (end == start):
        return array[start]
    middle = start + (end - start) // 2
    if (middle < end and array[middle + 1] < array[middle]):
        return array[middle]
    if (middle > start and array[middle] < array[middle - 1]):
        return array[middle - 1]
    if (array[start] > array[middle]):
        return locate_maximum(array, start, middle - 1)
    else:
        return locate_maximum(array, middle + 1, end)

def calculate_average(tuples_list):
    averages = [sum(values) / len(values) for values in zip(*tuples_list)]
    return averages

def count_duplicates(elements, size):  
    total = 0  
    for first in range(size):  
        for second in range(first + 1, size):  
            if (elements[first] == elements[second]):  
                total += 1  
    return total

import heapq

def top_costly_products(products, count):
    costly_products = heapq.nlargest(count, products, key=lambda p: p['price'])
    return costly_products

def sort_number_strings(strings_of_numbers):
    sorted_numbers = [int(num) for num in strings_of_numbers]
    sorted_numbers.sort()
    return sorted_numbers

import re

def substitute(text, character):
    regex = character + '{2,}'
    text = re.sub(regex, character, text)
    return text

def toggle_even_bits(num):
    result = 0; bit_position = 0; original_num = num    
    while(original_num > 0): 
        if (bit_position % 2 == 0): 
            result = result | (1 << bit_position)      
        bit_position = bit_position + 1
        original_num >>= 1 
    return num ^ result

def sort_floating_values(prices):
    sorted_prices = sorted(prices, key=lambda item: float(item[1]), reverse=True)
    return sorted_prices

def locate_substring(main_string, substring):
    if any(substring in s for s in main_string):
        return True
    return False

def is_subsequence(main_list, sub_list):
    is_sub = False
    if sub_list == []:
        is_sub = True
    elif sub_list == main_list:
        is_sub = True
    elif len(sub_list) > len(main_list):
        is_sub = False
    else:
        for idx in range(len(main_list)):
            if main_list[idx] == sub_list[0]:
                count = 1
                while (count < len(sub_list)) and (main_list[idx + count] == sub_list[count]):
                    count += 1
                if count == len(sub_list):
                    is_sub = True
    return is_sub

def verify_item(collection, item):
    is_present = all(value == item for value in collection)
    return is_present


if __name__ == "__main__":
    pass
