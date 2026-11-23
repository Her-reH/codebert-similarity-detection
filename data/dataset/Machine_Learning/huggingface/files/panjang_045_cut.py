import os
from sklearn.pipeline import Pipeline
import sys
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
from collections import Counter
import json
from sklearn.ensemble import RandomForestClassifier


import itertools

def remove_duplicate(list1):
    # Sort the list first
    sorted_list = sorted(list1)
    # Group and remove duplicates
    unique_elements = [item for item, _ in itertools.groupby(sorted_list)]
    return unique_elements

def insert_element(list, element):
    new_list = []
    for elt in list:
        new_list.append(element)
        new_list.append(elt)
    return new_list

def list_tuple(listx):
    # Convert the list to a tuple and return it
    return tuple(listx)

def Check_Solution(a, b, c):
    if b != 0:
        return "No"
    else:
        return "Yes"

import math

def is_not_prime(n):
    result = False
    divisors = range(2, int(math.sqrt(n)) + 1)
    
    for i in divisors:
        if n % i == 0:
            result = True
            break  # Early exit if a divisor is found
    
    return result

def find_Max(arr, low, high):
    # Base case: if high is less than low, return the first element
    if high < low:
        return arr[0]
    
    # Base case: if high equals low, return the element at low index
    if high == low:
        return arr[low]
    
    # Calculate the mid index
    mid = low + (high - low) // 2
    
    # Check if the element at mid is greater than the next element
    if mid < high and arr[mid + 1] < arr[mid]:
        return arr[mid]
    
    # Check if the element at mid is less than the previous element
    if mid > low and arr[mid] < arr[mid - 1]:
        return arr[mid - 1]
    
    # If the element at low is greater than the element at mid, search the left half
    if arr[low] > arr[mid]:
        return find_Max(arr, low, mid - 1)
    
    # Otherwise, search the right half
    return find_Max(arr, mid + 1, high)

def average_tuple(nums):
    # Initialize an empty list to store the averages
    averages = []
    
    # Transpose the input tuples to group corresponding elements
    transposed = zip(*nums)
    
    # Iterate over each group of elements
    for group in transposed:
        # Calculate the average of the current group
        avg = sum(group) / len(group)
        # Append the average to the result list
        averages.append(avg)
    
    # Return the list of averages
    return averages

def count_Pairs(arr, n):
    cnt = 0
    for j in range(1, n):
        for i in range(j):
            if arr[i] == arr[j]:
                cnt += 1
    return cnt

def expensive_items(items, n):
    # Use a lambda function to extract the price for comparison
    key_function = lambda s: s['price']
    # Find the n most expensive items using heapq
    most_expensive = heapq.nlargest(n, items, key=key_function)
    return most_expensive

import heapq

def sort_numeric_strings(nums_str):
    # Convert strings to integers
    converted_numbers = [int(x) for x in nums_str]
    # Sort the converted numbers
    sorted_numbers = sorted(converted_numbers)
    # Return the sorted list
    return sorted_numbers

import re

def replace(string, char):
    # Define the pattern to match multiple occurrences of the character
    pattern = char + '{2,}'
    
    # Substitute the pattern with a single occurrence of the character
    modified_string = re.sub(pattern, char, string)
    
    # Return the modified string
    return modified_string


if __name__ == "__main__":
    pass
