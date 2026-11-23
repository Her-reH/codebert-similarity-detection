from sklearn.ensemble import RandomForestClassifier
import random
from sklearn.neighbors import KNeighborsClassifier
from collections import Counter
import json
import os
import pandas as pd
from sklearn.model_selection import train_test_split


def return_sum(dict):
    total = 0
    values = dict.values()
    for value in values:
        total += value
    return total

from collections import Counter

def count_variable(a, b, c, d):
    # Create a Counter object with the given variables
    counter_obj = Counter(p=a, q=b, r=c, s=d)
    # Return the elements as a list
    return list(counter_obj.elements())

def test_duplicate(arraynums):
    # Create a set from the array to remove duplicates
    nums_set = set(arraynums)
    # Compare lengths to determine if duplicates exist
    return len(nums_set) != len(arraynums)

def big_diff(nums):
    maximum = max(nums)
    minimum = min(nums)
    difference = maximum - minimum
    return difference

def max_difference(test_list):
    # Calculate absolute differences for each pair
    differences = []
    for pair in test_list:
        a, b = pair
        diff = abs(b - a)
        differences.append(diff)
    
    # Find the maximum difference
    max_diff = max(differences)
    
    return max_diff

def get_Pairs_Count(arr, n, sum):
    count = 0  
    for j in range(1, n):  # Outer loop starts from 1 instead of 0
        for i in range(j):  # Inner loop runs from 0 to j-1
            if arr[i] + arr[j] == sum:
                count += 1
    return count

def multiple_to_single(L):
    # Convert each element in the list to a string
    str_list = map(str, L)
    # Join the string elements into a single string
    combined_str = "".join(str_list)
    # Convert the combined string to an integer
    result = int(combined_str)
    return result

def remove_kth_element(list1, L):
    # Extract the part of the list after the kth element
    second_part = list1[L:]
    # Extract the part of the list before the kth element
    first_part = list1[:L-1]
    # Combine the two parts to remove the kth element
    return first_part + second_part

def diameter_circle(r):
    # Calculate the diameter by doubling the radius
    return 2 * r

def maximum(a, b):
    # Reordered logic to achieve the same result
    if b > a:
        return b
    else:
        return a

import re

def remove_char(S):
    # Remove non-alphanumeric characters using regex
    return re.sub('[\W_]+', '', S)


if __name__ == "__main__":
    pass
