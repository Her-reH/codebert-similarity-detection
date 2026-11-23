from pathlib import Path
import os
from sklearn.ensemble import RandomForestClassifier
import math
from sklearn.pipeline import Pipeline
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
import json
import pandas as pd
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


import math

def calculate_tetrahedron_volume(side_length):
    tetrahedron_volume = (side_length ** 3 / (6 * math.sqrt(2)))
    return round(tetrahedron_volume, 2)

def calculate_average(values):
    sum_total = 0
    for num in values:
        sum_total += num
    return sum_total / len(values)

def bitwise_and_tuples(tuple1, tuple2):
    result = tuple(val1 & val2 for val1, val2 in zip(tuple1, tuple2))
    return result

def check_empty_dictionary(dictionary):
    if bool(dictionary):
        return False
    else:
        return True

def longest_common_subsequence(A, B, C, x, y, z):  
    dp = [[[0 for p in range(z+1)] for q in range(y+1)]  
          for r in range(x+1)]  
    for p in range(x+1):  
        for q in range(y+1):  
            for r in range(z+1):  
                if (p == 0 or q == 0 or r == 0):  
                    dp[p][q][r] = 0  
                elif (A[p-1] == B[q-1] and  
                      A[p-1] == C[r-1]):  
                    dp[p][q][r] = dp[p-1][q-1][r-1] + 1  
                else:  
                    dp[p][q][r] = max(max(dp[p-1][q][r],  
                    dp[p][q-1][r]),  
                                    dp[p][q][r-1])  
    return dp[x][y][z]

def find_max_pair(numbers):
    length = len(numbers)
    if length < 2:
        return None
    first = numbers[0]
    second = numbers[1]
    for i in range(0, length):
        for j in range(i + 1, length):
            if numbers[i] * numbers[j] > first * second:
                first = numbers[i]
                second = numbers[j]
    return first, second

def cylinder_lateral_area(radius, height):
    lateral_area = 2 * 3.1415 * radius * height
    return lateral_area

import re

def find_z_in_word(input_text):
        regex_pattern = '\Bz\B'
        if re.search(regex_pattern, input_text):
                return 'Found a match!'
        else:
                return 'Not matched!'

def find_three_numbers(array, size, target_sum):
    for first in range(0, size - 2):
        for second in range(first + 1, size - 1):
            for third in range(second + 1, size):
                if array[first] + array[second] + array[third] == target_sum:
                    return array[first], array[second], array[third]
    return False

def divide_list(original_list, split_index):
    return original_list[:split_index], original_list[split_index:]

def calculate_bell_number(num):
    bell_matrix = [[0 for row in range(num + 1)] for col in range(num + 1)]
    bell_matrix[0][0] = 1
    for row in range(1, num + 1):
        bell_matrix[row][0] = bell_matrix[row - 1][row - 1]
        for col in range(1, row + 1):
            bell_matrix[row][col] = bell_matrix[row - 1][col - 1] + bell_matrix[row][col - 1]
    return bell_matrix[num][0]

def calculate_ways(num):
    if (num == 0):
        return 0
    if (num == 1):
        return 1
    return calculate_ways(num - 1) + calculate_ways(num - 2)

import re

def strip_uppercase(input_string):
    remove_caps = lambda text: re.sub('[A-Z]', '', text)
    output = remove_caps(input_string)
    return output

def get_min_max_elements(input_tuple, N):
    result = []
    input_tuple = list(input_tuple)
    sorted_list = sorted(input_tuple)
    for index, value in enumerate(sorted_list):
        if index < N or index >= len(sorted_list) - N:
            result.append(value)
    result = tuple(result)
    return result

def combination_mod_prime(total, select, prime):
    if (select > total - select):
        select = total - select
    comb = [0 for idx in range(select + 1)]
    comb[0] = 1
    for idx in range(1, total + 1):
        for jdx in range(min(idx, select), 0, -1):
            comb[jdx] = (comb[jdx] + comb[jdx - 1]) % prime
    return comb[select]


if __name__ == "__main__":
    pass
