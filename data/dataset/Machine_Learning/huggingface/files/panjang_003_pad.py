from sklearn.model_selection import train_test_split
import pandas as pd
from sklearn.pipeline import Pipeline
import numpy as np
from pathlib import Path
import sys
from sklearn.preprocessing import StandardScaler
import math
from sklearn.linear_model import LogisticRegression


import re

def clean_text(input_string):
    regex_pattern = re.compile('[^\w]')
    return regex_pattern.sub('', input_string)

def average_Odd(n):
    if n % 2 == 0:
        return "Invalid Input"
    total = 0
    count = 0
    for i in range(n, 0, -2):
        count += 1
        total += i
    return total // count

def pell_number(n):
    if n <= 2:
        return n
    prev1, prev2 = 1, 2
    current = 0
    i = 3
    while i <= n:
        current = 2 * prev2 + prev1
        prev1 = prev2
        prev2 = current
        i += 1
    return current

def geometric_sum(n):
    total = 0
    while n >= 0:
        total += 1 / (2 ** n)
        n -= 1
    return total

def maximum_sum(arr, n):
    # Calculate the maximum sum increasing subsequence from the start
    increasing_sum = arr.copy()
    for i in range(n):
        for j in range(i):
            if arr[i] > arr[j] and increasing_sum[i] < increasing_sum[j] + arr[i]:
                increasing_sum[i] = increasing_sum[j] + arr[i]

    # Calculate the maximum sum increasing subsequence from the end
    decreasing_sum = arr.copy()
    for i in range(n - 1, -1, -1):
        for j in range(n - 1, i, -1):
            if arr[i] > arr[j] and decreasing_sum[i] < decreasing_sum[j] + arr[i]:
                decreasing_sum[i] = decreasing_sum[j] + arr[i]

    # Find the maximum sum of the bitonic subsequence
    result = float("-inf")
    for i in range(n):
        result = max(result, increasing_sum[i] + decreasing_sum[i] - arr[i])

    return result

def calculate_volume(dimensions):
    """
    Calculate the volume of a cuboid.
    :param dimensions: A tuple containing the length, width, and height of the cuboid
    :return: The volume of the cuboid
    """
    volume = 1
    for dim in dimensions:
        volume *= dim
    return volume

def remove_negs(num_list):
    i = 0
    while i < len(num_list):
        if num_list[i] < 0:
            num_list.pop(i)
        else:
            i += 1
    return num_list

import re

def check_decimal(number):
    pattern = re.compile(r"""^[0-9]+(\.[0-9]{1,2})?$""")
    if pattern.match(number):
        return True
    return False

def count_characters(text, character):
    total = 0
    i = 0
    while i < len(text):
        if text[i] == character:
            total += 1
        i += 1
    return total

def sum_nums(a, b, start, end):
    total = a + b
    return 20 if start <= total < end else total

def common_element(list1, list2):
    for x in list1:
        if x in list2:
            return True
    return False

def calculate_circle_area(radius):
    """
    Calculate the area of a circle.
    :param radius: The radius of the circle
    :return: The area of the circle
    """
    if radius <= 0:
        return 0
    else:
        return 3.1415 * radius ** 2

def get_Char(strr):
    summ = sum((ord(char) - ord('a') + 1) for char in strr)
    return chr(ord('z')) if summ % 26 == 0 else chr(ord('a') + (summ % 26) - 1)

NO_OF_CHARS = 256

def convert_str_to_list(s): 
    return [char for char in s]

def convert_list_to_str(lst): 
    return ''.join(lst)

def create_char_count_array(s): 
    char_count = [0] * NO_OF_CHARS 
    for char in s: 
        char_count[ord(char)] += 1
    return char_count 

def filter_unwanted_chars(main_str, filter_str): 
    char_count = create_char_count_array(filter_str) 
    result_index = 0
    main_list = convert_str_to_list(main_str) 
    for i in range(len(main_list)): 
        current_char = main_list[i] 
        if char_count[ord(current_char)] == 0: 
            main_list[result_index] = main_list[i] 
            result_index += 1
    return convert_list_to_str(main_list[:result_index])

def sort_matrix_by_row_sum(matrix):
    """
    Sorts a given matrix in ascending order based on the sum of its rows.

    Parameters:
    matrix (list of lists): The input matrix to be sorted.

    Returns:
    list of lists: The sorted matrix.
    """
    # Edge case: If the matrix is empty, return it as is
    if not matrix:
        return matrix

    # Calculate the sum of each row and store it with the row
    rows_with_sum = [(sum(row), row) for row in matrix]

    # Sort the rows based on their sums
    rows_with_sum.sort(key=lambda x: x[0])

    # Extract the sorted rows (without the sums)
    sorted_matrix = [row for (_, row) in rows_with_sum]

    return sorted_matrix


# Test cases
if __name__ == "__main__":
    # Test case 1: Normal matrix
    matrix1 = [
        [3, 1, 2],
        [6, 5, 4],
        [9, 7, 8]
    ]
    print("Original Matrix 1:")
    for row in matrix1:
        print(row)
    sorted_matrix1 = sort_matrix_by_row_sum(matrix1)
    print("Sorted Matrix 1:")
    for row in sorted_matrix1:
        print(row)

    # Test case 2: Matrix with duplicate row sums
    matrix2 = [
        [1, 2],
        [2, 1],
        [3, 0]
    ]
    print("\nOriginal Matrix 2:")
    for row in matrix2:
        print(row)
    sorted_matrix2 = sort_matrix_by_row_sum(matrix2)
    print("Sorted Matrix 2:")
    for row in sorted_matrix2:
        print(row)

    # Test case 3: Empty matrix
    matrix3 = []
    print("\nOriginal Matrix 3:")
    print(matrix3)
    sorted_matrix3 = sort_matrix_by_row_sum(matrix3)
    print("Sorted Matrix 3:")
    print(sorted_matrix3)

    # Test case 4: Single-row matrix
    matrix4 = [[5, 3, 1]]
    print("\nOriginal Matrix 4:")
    for row in matrix4:
        print(row)
    sorted_matrix4 = sort_matrix_by_row_sum(matrix4)
    print("Sorted Matrix 4:")
    for row in sorted_matrix4:
        print(row)

def sum_of_positive_numbers(numbers):
    """
    Calculate the sum of positive numbers in a given list.

    Parameters:
    numbers (list): A list of numbers (integers or floats).

    Returns:
    int/float: The sum of positive numbers. If no positive numbers exist, returns 0.
    """
    # Use a lambda function to filter and sum positive numbers
    positive_sum = sum(filter(lambda x: x > 0, numbers))
    
    return positive_sum

def main():
    # Example list of numbers
    numbers = [-10, 20, -30, 40, 5, -2, 0]
    
    # Call the function and print the result
    result = sum_of_positive_numbers(numbers)
    print(f"The sum of positive numbers is: {result}")

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    pass
