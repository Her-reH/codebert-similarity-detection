from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from pathlib import Path
from sklearn.model_selection import train_test_split
import json
import os
from sklearn.neighbors import KNeighborsClassifier
import random
import sys
import joblib


def combination_value(a, b): 
    if (b == 0 or b == a): 
        return 1
    return (combination_value(a - 1, b - 1) 
            + combination_value(a - 1, b)) 

def rencontres_count(x, y): 
    if (x == 0 and y == 0): 
        return 1
    if (x == 1 and y == 0): 
        return 0
    if (y == 0): 
        return ((x - 1) * (rencontres_count(x - 1, 0) + rencontres_count(x - 2, 0))) 
    return (combination_value(x, y) * rencontres_count(x - y, 0))

def convert_set_to_tuple(input_set):
    result_tuple = tuple(sorted(input_set))
    return result_tuple

import math as mathematics

def find_Position(array, size, divisor): 
    for index in range(size): 
        array[index] = (array[index] // divisor + (array[index] % divisor != 0))  
    position, maximum = -1, -1
    for index in range(size - 1, -1, -1): 
        if (maximum < array[index]): 
            maximum = array[index] 
            position = index 
    return position + 1

def find_leftmost_unset_bit(number): 


    if not (number & (number + 1)): 


        return number 


    position, temp_num, bit_count = 0, number, 0 


    while temp_num: 


        if not (temp_num & 1): 


            position = bit_count      


        bit_count += 1; temp_num >>= 1


    return (number | (1 << (position)))

import math

def calculate_divisor_sum(value): 
    total = 1
    divisor = 2
    while(divisor * divisor <= value): 
        if (value % divisor == 0): 
            total = (total + divisor + math.floor(value / divisor))
        divisor += 1
    return total

def are_numbers_equivalent(num_a, num_b): 
    return calculate_divisor_sum(num_a) == calculate_divisor_sum(num_b)

def find_first_repeated_char(input_str):
    char_count = {}
    for character in input_str:
        if character in char_count:
            return character
        else:
            char_count[character] = 0
    return '\0'

def find_common_tuples(list_a, list_b):
    common_elements = set([tuple(sorted(item)) for item in list_a]) & set([tuple(sorted(item)) for item in list_b])
    return common_elements

def check_magic_square(matrix):

    size = len(matrix[0])

    sums = []

    sums.extend([sum(row) for row in matrix])   

    for column in range(size):

        sums.append(sum(matrix[row][column] for row in range(size)))

    diagonal1 = 0

    for i in range(0, size):

        diagonal1 += matrix[i][i]

    sums.append(diagonal1)      

    diagonal2 = 0

    for i in range(size - 1, -1, -1):

        diagonal2 += matrix[i][i]

    sums.append(diagonal2)

    if len(set(sums)) > 1:

        return False

    return True

def find_max_product(numbers):
    import heapq
    top_three, bottom_two = heapq.nlargest(3, numbers), heapq.nsmallest(2, numbers)
    return max(top_three[0] * top_three[1] * top_three[2], top_three[0] * bottom_two[0] * bottom_two[1])


if __name__ == "__main__":
    pass
