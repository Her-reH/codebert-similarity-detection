from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
import json
from collections import Counter
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
import sys
import matplotlib.pyplot as plt
import os


import itertools

def remove_duplicates(input_list):
    input_list.sort()
    unique_list = []
    for key, group in itertools.groupby(input_list):
        unique_list.append(key)
    return unique_list

def insert_element(lst, element):
    new_list = []
    for elt in lst:
        new_list.append(element)
        new_list.append(elt)
    return new_list

def list_to_tuple(input_list):
    """
    Convert a list into a tuple using a loop.
    :param input_list: The list to be converted
    :return: A tuple created from the list
    """
    result = ()
    for item in input_list:
        result += (item,)
    return result

def Verify_Answer(x, y, z):
    return "Yes" if y == 0 else "No"

import math

def check_non_prime(n):
    if n < 2:
        return True
    i = 2
    while i <= int(math.sqrt(n)):
        if n % i == 0:
            return True
        i += 1
    return False

def find_Max(arr, low, high):
    if high < low:
        return arr[0]
    if low == high:
        return arr[low]
    
    mid = low + (high - low) // 2
    
    if mid < high and arr[mid + 1] < arr[mid]:
        return arr[mid]
    if mid > low and arr[mid] < arr[mid - 1]:
        return arr[mid - 1]
    
    if arr[low] > arr[mid]:
        high = mid - 1
    else:
        low = mid + 1
    
    return find_Max(arr, low, high)

def average_tuple(nums):
    result = []
    for i in range(len(nums[0])):
        total = 0
        for j in range(len(nums)):
            total += nums[j][i]
        result.append(total / len(nums))
    return result

def count_pairs(arr, n):
    cnt = 0
    i = 0
    while i < n:
        j = i + 1
        while j < n:
            if arr[i] == arr[j]:
                cnt += 1
            j += 1
        i += 1
    return cnt

import heapq

def top_costly_items(items, n):
    costly_items = []
    for item in items:
        if len(costly_items) < n:
            heapq.heappush(costly_items, (item['price'], item))
        else:
            heapq.heappushpop(costly_items, (item['price'], item))
    return [item for (_, item) in costly_items]

def sort_numeric_strings(nums_str):
    result = []
    for num in nums_str:
        result.append(int(num))
    for i in range(len(result)):
        for j in range(i + 1, len(result)):
            if result[i] > result[j]:
                result[i], result[j] = result[j], result[i]
    return result

def replace(string, char):
    """
    Replace multiple occurrences of a character with a single instance.
    :param string: The input string to process
    :param char: The character to replace
    :return: The processed string
    """
    result = ""
    prev_char = None
    for current_char in string:
        if current_char == char and prev_char == char:
            continue  # Skip multiple occurrences
        result += current_char
        prev_char = current_char
    return result

def toggle_even_bits(n):
    result = 0
    position = 0
    num = n
    while num > 0:
        if position % 2 == 0:
            result |= (1 << position)
        position += 1
        num = num >> 1
    return n ^ result

def sort_floats(prices):
    """
    Sort a list of tuples based on the float value in the second position in descending order.
    :param prices: List of tuples containing prices
    :return: Sorted list of tuples
    """
    sorted_prices = []
    for item in prices:
        inserted = False
        for i in range(len(sorted_prices)):
            if float(item[1]) > float(sorted_prices[i][1]):
                sorted_prices.insert(i, item)
                inserted = True
                break
        if not inserted:
            sorted_prices.append(item)
    return sorted_prices

def check_substring(main_string, substring):
    for s in main_string:
        if substring in s:
            return True
    return False

def is_subsequence(main_list, sub_list):
    is_sub = False
    if not sub_list:
        is_sub = True
    elif main_list == sub_list:
        is_sub = True
    elif len(sub_list) > len(main_list):
        is_sub = False
    else:
        for idx in range(len(main_list)):
            if main_list[idx] == sub_list[0]:
                match_length = 1
                while match_length < len(sub_list) and main_list[idx + match_length] == sub_list[match_length]:
                    match_length += 1
                if match_length == len(sub_list):
                    is_sub = True
    return is_sub

def verify_element(lst, elem):
    for item in lst:
        if item != elem:
            return False
    return True

def nth_term_of_ap(first_term: int, common_difference: int, n: int) -> int:
    """
    Calculate the nth term of an arithmetic progression (AP).

    The nth term of an AP is given by the formula:
    nth_term = first_term + (n - 1) * common_difference

    Parameters:
    first_term (int): The first term of the AP.
    common_difference (int): The common difference between consecutive terms.
    n (int): The term number to find (must be a positive integer).

    Returns:
    int: The nth term of the AP.

    Raises:
    ValueError: If n is not a positive integer.
    """
    # Validate input: n must be a positive integer
    if not isinstance(n, int) or n < 1:
        raise ValueError("n must be a positive integer.")

    # Calculate the nth term using the AP formula
    nth_term = first_term + (n - 1) * common_difference
    return nth_term


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (2, 3, 5),  # First term = 2, common difference = 3, n = 5 → Expected: 14
        (10, -2, 4),  # First term = 10, common difference = -2, n = 4 → Expected: 4
        (0, 5, 10),  # First term = 0, common difference = 5, n = 10 → Expected: 45
        (7, 0, 3),  # First term = 7, common difference = 0, n = 3 → Expected: 7
    ]

    for first_term, common_difference, n in test_cases:
        try:
            result = nth_term_of_ap(first_term, common_difference, n)
            print(f"First term: {first_term}, Common difference: {common_difference}, n: {n} → nth term: {result}")
        except ValueError as e:
            print(f"Error: {e}")

import math

def surface_area_square_pyramid(base_length, height):
    """
    Calculate the surface area of a square pyramid.

    Parameters:
    base_length (float): The length of one side of the square base.
    height (float): The height of the pyramid from the base to the apex.

    Returns:
    float: The surface area of the square pyramid.
    """
    if base_length <= 0 or height <= 0:
        raise ValueError("Base length and height must be positive numbers.")

    # Calculate the area of the base
    base_area = base_length ** 2
    
    # Calculate the slant height using the Pythagorean theorem
    slant_height = math.sqrt((base_length / 2) ** 2 + height ** 2)
    
    # Calculate the area of the triangular sides
    lateral_area = 2 * base_length * slant_height
    
    # Total surface area
    total_surface_area = base_area + lateral_area
    
    return total_surface_area

def main():
    # Example values for base length and height
    base_length = 4.0  # Length of one side of the base
    height = 5.0       # Height of the pyramid

    # Calculate and print the surface area
    try:
        area = surface_area_square_pyramid(base_length, height)
        print(f"The surface area of the square pyramid is: {area:.2f} square units")
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()

def calculate_average(numbers: list) -> float:
    """
    Calculate the average of a list of numbers.

    Parameters:
    numbers (list): A list of numeric values (integers or floats).

    Returns:
    float: The average of the numbers, or None if the list is empty.
    """
    # Handle edge case: empty list
    if not numbers:
        return None

    # Calculate the sum of the numbers
    total_sum = sum(numbers)

    # Calculate the average by dividing the sum by the number of elements
    average = total_sum / len(numbers)

    return average

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        [1, 2, 3, 4, 5],  # Normal case
        [10, 20, 30],     # Another normal case
        [],               # Empty list
        [42],             # Single element
        [-1, 0, 1],       # Negative, zero, and positive numbers
        [1.5, 2.5, 3.5]   # Floating-point numbers
    ]

    for test in test_cases:
        result = calculate_average(test)
        print(f"Input: {test}")
        print(f"Average: {result}")
        print("---")


if __name__ == "__main__":
    pass
