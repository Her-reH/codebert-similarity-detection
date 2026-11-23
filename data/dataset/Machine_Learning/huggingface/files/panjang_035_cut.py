import json
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
import os
import math
from pathlib import Path
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier


import math

def volume_tetrahedron(num):
    # Compute the volume of a regular tetrahedron
    # Formula: (edge_length^3) / (6 * sqrt(2))
    volume = (num ** 3 / (6 * math.sqrt(2)))	
    # Round the result to 2 decimal places for precision
    return round(volume, 2)

def sum_num(numbers):
    # Initialize a variable to store the cumulative sum
    total = 0
    # Iterate through each number in the list
    for x in numbers:
        # Add the current number to the total
        total += x
    # Return the average by dividing the total by the number of elements
    return total/len(numbers)

def and_tuples(test_tup1, test_tup2):
    # Perform bitwise AND operation on corresponding elements of the two tuples
    res = tuple(ele1 & ele2 for ele1, ele2 in zip(test_tup1, test_tup2))
    # Return the resulting tuple
    return res

def my_dict(dict1):
    # Check if the dictionary is non-empty
    if bool(dict1):
        # Return False if the dictionary is not empty
        return False
    else:
        # Return True if the dictionary is empty
        return True

def lcs_of_three(X, Y, Z, m, n, o):
    # Initialize a 3D list to store the lengths of longest common subsequences
    L = [[[0 for i in range(o+1)] for j in range(n+1)] 
         for k in range(m+1)] 
    
    # Iterate through each dimension of the 3D list
    for i in range(m+1): 
        for j in range(n+1): 
            for k in range(o+1): 
                # Base case: if any of the indices is 0, set the value to 0
                if (i == 0 or j == 0 or k == 0): 
                    L[i][j][k] = 0
                # If characters match, increment the value from the diagonal
                elif (X[i-1] == Y[j-1] and
                      X[i-1] == Z[k-1]): 
                    L[i][j][k] = L[i-1][j-1][k-1] + 1
                # Otherwise, take the maximum value from adjacent cells
                else: 
                    L[i][j][k] = max(max(L[i-1][j][k], 
                                         L[i][j-1][k]), 
                                     L[i][j][k-1]) 
    
    # Return the value at the bottom-right corner of the 3D list
    return L[m][n][o]

def max_product(arr):
    # Determine the length of the input array
    arr_len = len(arr)
    # If the array has fewer than 2 elements, return None
    if (arr_len < 2):
        return None
    # Initialize two variables to store the first two elements
    x = arr[0]; y = arr[1]
    # Iterate through the array to find the pair with the maximum product
    for i in range(0, arr_len):
        for j in range(i + 1, arr_len):
            # Update x and y if a higher product is found
            if (arr[i] * arr[j] > x * y):
                x = arr[i]; y = arr[j]
    # Return the pair with the maximum product
    return x, y

def lateralsuface_cylinder(r, h):
    # Computes the lateral surface area of a cylinder
    # r: radius of the cylinder
    # h: height of the cylinder
    # Returns: lateral surface area
    lateralsurface = 2 * 3.1415 * r * h
    return lateralsurface

import re

def text_match_wordz_middle(text):
    # Define the pattern to search for 'z' in the middle of a word
    patterns = '\Bz\B'
    # Check if the pattern exists in the input text
    if re.search(patterns, text):
        # Return this message if a match is found
        return 'Found a match!'
    else:
        # Return this message if no match is found
        return 'Not matched!'

def find_triplet_array(A, arr_size, sum):
    # Loop through the array to find a triplet that sums to the target value
    for i in range(0, arr_size - 2):
        # Second loop to select the second element of the triplet
        for j in range(i + 1, arr_size - 1):
            # Third loop to select the third element of the triplet
            for k in range(j + 1, arr_size):
                # Check if the sum of the three elements matches the target
                if A[i] + A[j] + A[k] == sum:
                    # Return the triplet if a match is found
                    return A[i], A[j], A[k]
    # Return False if no triplet is found
    return False

def split_two_parts(list1, L):
    # Divide the list into two segments: first L elements and the remaining ones
    return list1[:L], list1[L:]


if __name__ == "__main__":
    pass
