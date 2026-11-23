from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
import numpy as np
import math
import json
import joblib
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import sys


import math

def volume_sphere(r):
    pi_value = math.pi
    radius_cubed = r * r * r
    volume = (4 / 3) * pi_value * radius_cubed
    return volume

def count_X(tup, x):
    # Initialize the counter
    count = 0
    
    # Iterate through the tuple
    for ele in tup:
        # Check if the current element matches x
        if ele == x:
            # Increment the counter
            count += 1
    
    # Return the final count
    return count

def fifth_Power_Sum(n):
    sm = 0
    for i in range(1, n + 1):
        sm = sm + (i * i * i * i * i)
    return sm

def is_num_keith(x):
    terms = []
    temp = x
    n = 0
    while (temp > 0):
        terms.append(temp % 10)
        temp = int(temp / 10)
        n += 1
    terms.reverse()
    i = n
    next_term = 0
    while (next_term < x):
        next_term = 0
        for j in range(1, n + 1):
            next_term += terms[i - j]
        terms.append(next_term)
        i += 1
    return (next_term == x)

def extract_nth_element(list1, n):
    # Initialize an empty list to store the results
    result = []
    
    # Iterate through each sublist in the input list
    for sublist in list1:
        # Append the nth element of the sublist to the result list
        result.append(sublist[n])
    
    # Return the final result list
    return result

def convert_list_dictionary(l1, l2, l3):
    # Combine the lists into tuples using zip
    combined = zip(l1, l2, l3)
    
    # Create the result by iterating over the combined tuples
    result = []
    for x, y, z in combined:
        # Build the nested dictionary structure
        nested_dict = {x: {y: z}}
        result.append(nested_dict)
    
    return result

def tuple_str_int(test_str):
    # Remove unwanted characters and split the string
    cleaned_str = test_str.replace('(', '').replace(')', '').replace('...', '')
    split_str = cleaned_str.split(', ')
    
    # Convert each element to an integer and create a tuple
    res = tuple(int(num) for num in split_str)
    
    return res


if __name__ == "__main__":
    pass
