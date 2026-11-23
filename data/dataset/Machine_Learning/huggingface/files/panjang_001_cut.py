from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
from sklearn.neighbors import KNeighborsClassifier
import sys
from collections import Counter
from pathlib import Path


def calculate_profit(original_price, selling_price):
    if original_price > selling_price:
        loss = original_price - selling_price
        return loss
    else:
        return None

from collections import defaultdict

def count_frequency(input_tuple):
    frequency_map = defaultdict(int)
    for item in input_tuple:
        frequency_map[item] += 1
    return str(dict(frequency_map))

def count_matching_triplets(arr1, arr2, arr3):
    total_matches = sum(x == y == z for x, y, z in zip(arr1, arr2, arr3))
    return total_matches

def count_min_frequency(size, numbers):
    min_num = numbers[0]
    count = 1
    for j in range(1, size):
        if numbers[j] < min_num:
            min_num = numbers[j]
            count = 1
        elif numbers[j] == min_num:
            count += 1
    return count

def Determine_Solutions(x, y, z):
    discriminant = (y * y) - (4 * x * z)
    if discriminant > 0:
        return "2 solutions"
    elif discriminant == 0:
        return "1 solution"
    else:
        return "No solutions"

def calculate_odd_sum(num):  
    count = (num + 1) // 2  
    total = count * count  
    return total  

def sum_in_range(start, end):  
    return calculate_odd_sum(end) - calculate_odd_sum(start - 1)

def count_swaps(string1, string2):
    swap_count = 0
    for index in range(len(string1)):
        if string1[index] != string2[index]:
            swap_count += 1
    if swap_count % 2 == 0:
        return (swap_count // 2)
    else:
        return ("Not Possible")

def calculate_odd_length_sum(array):
    total_sum = 0
    length = len(array)
    for index in range(length):
        total_sum += ((((index + 1) * (length - index) + 1) // 2) * array[index])
    return total_sum

def retrieve_element(sequence, position):
    element = sequence[position]
    return element

def find_second_minimum(values):
    if len(values) < 2:
        return
    if len(values) == 2 and values[0] == values[1]:
        return
    duplicates = set()
    unique_values = []
    for num in values:
        if num not in duplicates:
            unique_values.append(num)
            duplicates.add(num)
    unique_values.sort()
    return unique_values[1]


if __name__ == "__main__":
    pass
