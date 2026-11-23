from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
import sys
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier


import re

def remove_lowercase(input_string):
    # Define the lambda function to remove lowercase letters
    remove_lower = lambda text: re.sub('[a-z]', '', text)
    
    # Apply the lambda function to the input string
    processed_string = remove_lower(input_string)
    
    # Return the processed string
    return processed_string

def lateralsurface_cube(side_length):
    # Calculate the lateral surface area of a cube
    area = side_length * side_length
    lateral_surface_area = 4 * area
    return lateral_surface_area

def max_product_tuple(list1):
    products = [abs(x * y) for x, y in list1]
    result_max = max(products)
    return result_max

def max_sub_array_sum_repeated(a, n, k):
    max_so_far = -2147483648
    max_ending_here = 0
    total_iterations = n * k
    
    for i in range(total_iterations):
        current_element = a[i % n]
        max_ending_here += current_element
        
        if max_ending_here < 0:
            max_ending_here = 0
            
        if max_so_far < max_ending_here:
            max_so_far = max_ending_here
            
    return max_so_far

def get_Number(n, k):
    arr = [0] * n
    even = 2
    i = 0
    
    while even <= n:
        arr[i] = even
        i += 1
        even += 2
    
    odd = 1
    while odd <= n:
        arr[i] = odd
        i += 1
        odd += 2
    
    return arr[k - 1]

import re

def pass_validity(p):
    x = True
    if (len(p) < 6 or len(p) > 12):
        x = False
    elif re.search("\s", p):
        x = False
    elif not re.search("[a-z]", p):
        x = False
    elif not re.search("[A-Z]", p):
        x = False
    elif not re.search("[0-9]", p):
        x = False
    elif not re.search("[$#@]", p):
        x = False
    else:
        return True

    if x:
        return False

import heapq as hq

def raw_heap(rawheap):
    # Convert the list into a heap structure
    heapified_list = rawheap.copy()
    hq.heapify(heapified_list)
    # Return the heapified list
    return heapified_list

from collections import Counter

def max_char(str1):
    temp = Counter(str1)
    # Reordered the logic to first find the maximum count, then the corresponding character
    max_count = max(temp.values())
    max_char = next(char for char, count in temp.items() if count == max_count)
    return max_char

def comb_sort(nums):
    shrink_fact = 1.3
    gaps = len(nums)
    swapped = True
    i = 0

    while gaps > 1 or swapped:
        gaps = int(float(gaps) / shrink_fact)
        i = 0
        swapped = False

        while i + gaps < len(nums):
            if nums[i] > nums[i + gaps]:
                nums[i], nums[i + gaps] = nums[i + gaps], nums[i]
                swapped = True
            i += 1

    return nums

import datetime

def check_date(m, d, y):
    try:
        # Reordered the mapping and date creation steps
        y, m, d = map(int, (y, m, d))
        datetime.date(y, m, d)
        return True
    except ValueError:
        return False

def longest_increasing_subsequence(arr):
    n = len(arr)
    longest_increasing_subsequence = [1] * n

    # Reordered the loops and conditions
    for j in range(n):
        for i in range(j + 1, n):
            if arr[i] > arr[j] and longest_increasing_subsequence[i] < longest_increasing_subsequence[j] + 1:
                longest_increasing_subsequence[i] = longest_increasing_subsequence[j] + 1

    # Reordered the maximum calculation
    maximum = max(longest_increasing_subsequence) if n > 0 else 0
    return maximum

def count_digits(num1, num2):
    count = 0
    number = num1 + num2
    
    while number > 0:
        count += 1
        number = number // 10
    
    return count

import re

def remove_whitespaces(text1):
    # Use regex to remove all whitespace characters
    cleaned_text = re.sub(r'\s+', '', text1)
    return cleaned_text


if __name__ == "__main__":
    pass
