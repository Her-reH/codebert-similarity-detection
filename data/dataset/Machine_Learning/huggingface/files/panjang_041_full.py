import os
import pandas as pd
import json
from collections import Counter
import math
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import matplotlib.pyplot as plt
import random


def find_unique_numbers(nums):
    unique_nums = []
    for num in nums:
        if nums.count(num) == 1:
            unique_nums.append(num)
    return unique_nums

def find_smallest_divisor(num):
    if num % 2 == 0:
        return 2
    divisor = 3
    for _ in range(divisor, int(num**0.5) + 1, 2):
        if num % divisor == 0:
            return divisor
        divisor += 2
    return num

def count_char_position(input_str):
    char_count = 0
    i = 0
    while i < len(input_str):
        if i == ord(input_str[i].lower()) - ord('a'):
            char_count += 1
        i += 1
    return char_count

import math

def calculate_fourth_power_sum(n):
    total = 0
    i = 1
    while i <= n:
        total += math.pow(i, 4)
        i += 1
    return total

from collections import defaultdict

def count_occurrences(input_list):
    occurrence_map = defaultdict(int)
    for item in input_list:
        sorted_item = tuple(sorted(item))
        occurrence_map[sorted_item] += 1
    return dict(occurrence_map)

def validate_string(input_str):
    has_letter = any(char.isalpha() for char in input_str)
    has_digit = any(char.isdigit() for char in input_str)
    return has_letter and has_digit

def reverse_string_list(stringlist):
    result = []
    for s in stringlist:
        reversed_str = ''
        for char in reversed(s):
            reversed_str += char
        result.append(reversed_str)
    return result

import re

keyword = 'fox'
phrase = 'The quick brown fox jumps over the lazy dog.'

def search_for_literal(phrase, keyword):
    found_match = re.search(keyword, phrase)
    start_pos = found_match.start()
    end_pos = found_match.end()
    return (found_match.re.pattern, start_pos, end_pos)

def merge_tuples(tuple1, tuple2):
    """
    Combines two tuples into a single tuple.
    :param tuple1: The first tuple to merge
    :param tuple2: The second tuple to merge
    :return: A new tuple containing elements from both tuples
    """
    combined = (*tuple1, *tuple2)
    return combined

import re

def modify_text(input_text):
    modified_text = input_text.replace(" ", "_")
    return modified_text

# Example usage
text = 'Python Exercises'
result = modify_text(text)
print(result)

def multiply_even_odd(numbers):
    even_num = -1
    odd_num = -1
    for num in numbers:
        if even_num == -1 and num % 2 == 0:
            even_num = num
        if odd_num == -1 and num % 2 != 0:
            odd_num = num
        if even_num != -1 and odd_num != -1:
            break
    return even_num * odd_num

def filter_words(lines, phrases):
    filtered_lines = []
    for sentence in lines:
        words = sentence.split()
        filtered_words = []
        for word in words:
            include_word = True
            for phrase in phrases:
                if phrase in word:
                    include_word = False
                    break
            if include_word:
                filtered_words.append(word)
        filtered_lines.append(' '.join(filtered_words))
    return filtered_lines

import heapq

def find_smallest_numbers(numbers, k):
    if k <= 0:
        return []
    
    heap = []
    for num in numbers:
        if len(heap) < k:
            heapq.heappush(heap, -num)  # Use negative numbers for max-heap behavior
        else:
            if -num > heap[0]:
                heapq.heappop(heap)
                heapq.heappush(heap, -num)
    
    return sorted([-x for x in heap])


if __name__ == "__main__":
    pass
