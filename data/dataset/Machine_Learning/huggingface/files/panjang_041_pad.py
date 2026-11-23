import pandas as pd
import math
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from collections import Counter
import matplotlib.pyplot as plt
import json
import os
import joblib
import random
from sklearn.ensemble import RandomForestClassifier


def two_unique_nums(nums):
    unique_numbers = []
    for num in nums:
        if nums.count(num) == 1:
            unique_numbers.append(num)
    return unique_numbers

def smallest_Divisor(n):
    # Check if n is divisible by 2 first
    if (n % 2 == 0):
        return 2
    
    # Initialize i to 3
    i = 3
    
    # Loop through odd numbers up to sqrt(n)
    while (i * i <= n):
        # Check if n is divisible by i
        if (n % i == 0):
            return i
        # Increment i by 2 to skip even numbers
        i += 2
    
    # If no divisor found, return n itself
    return n

def count_char_position(str1):
    count_chars = 0
    for index, char in enumerate(str1):
        if index == ord(char) - ord('A') or index == ord(char) - ord('a'):
            count_chars += 1
    return count_chars

import math

def fourth_Power_Sum(n):
    # Initialize the sum variable
    sum = 0
    # Create a range of numbers from 1 to n
    numbers = range(1, n + 1)
    # Iterate through the range and calculate the fourth power
    for i in numbers:
        power = i * i * i * i
        # Accumulate the sum
        sum = sum + power
    # Return the final sum
    return sum

from collections import Counter

def check_occurences(test_list):
    # Map sorted tuples to the list elements
    sorted_tuples = map(sorted, test_list)
    # Convert sorted tuples to tuples for hashing
    tuple_elements = tuple(ele for ele in sorted_tuples)
    # Count occurrences using Counter
    res = dict(Counter(tuple_elements))
    return res

def check_String(str):
    flag_n = False
    flag_l = False
    for i in str:
        if i.isdigit():
            flag_n = True
        if i.isalpha():
            flag_l = True
    return flag_l and flag_n

def reverse_string_list(stringlist):
    reversed_list = []
    for x in stringlist:
        reversed_list.append(x[::-1])
    return reversed_list

import re

text = 'The quick brown fox jumps over the lazy dog.'
pattern = 'fox'

def find_literals(pattern, text):
    match = re.search(pattern, text)
    
    end_index = match.end()
    start_index = match.start()
    
    # Return the indices and pattern in a different order
    return (start_index, end_index, match.re.pattern)

def concatenate_nested(test_tup1, test_tup2):
    combined_tuple = test_tup2 + test_tup1
    return combined_tuple

import re

def replace_spaces(text):
    text = text.replace(" ", "_")
    return text

def restore_spaces(text):
    text = text.replace("_", " ")
    return text

text = 'Python Exercises'
modified_text = replace_spaces(text)
restored_text = restore_spaces(modified_text)

def mul_even_odd(list1):
    first_odd = next((el for el in list1 if el % 2 != 0), -1)
    first_even = next((el for el in list1 if el % 2 == 0), -1)
    return first_even * first_odd

def remove_words(list1, charlist):
    new_list = []
    
    for line in list1:
        filtered_words = []
        for word in line.split():
            if not any(phrase in word for phrase in charlist):
                filtered_words.append(word)
        new_line = ' '.join(filtered_words)
        new_list.append(new_line)
    
    return new_list

import heapq

def small_nnum(list1, n):
    # Reordered implementation to find the smallest n numbers
    result = heapq.nsmallest(n, list1)
    return result

def nth_hexagonal_number(n: int) -> int:
    """
    Calculate the nth hexagonal number.

    The nth hexagonal number is given by the formula: H_n = n * (2n - 1)

    Parameters:
    n (int): The position of the hexagonal number to calculate (must be a positive integer).

    Returns:
    int: The nth hexagonal number.

    Raises:
    ValueError: If n is not a positive integer.
    """
    # Validate input: n must be a positive integer
    if not isinstance(n, int) or n < 1:
        raise ValueError("Input must be a positive integer.")

    # Calculate the nth hexagonal number using the formula
    return n * (2 * n - 1)

# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        1,  # First hexagonal number
        2,  # Second hexagonal number
        5,  # Fifth hexagonal number
        10, # Tenth hexagonal number
        0,  # Invalid input (edge case)
        -3, # Invalid input (edge case)
        "a" # Invalid input (edge case)
    ]

    for n in test_cases:
        try:
            result = nth_hexagonal_number(n)
            print(f"The {n}th hexagonal number is: {result}")
        except ValueError as e:
            print(f"Error for input {n}: {e}")

import heapq
from typing import Iterator, List

def merge_sorted_inputs(*sorted_inputs: Iterator[int]) -> Iterator[int]:
    """
    Merge multiple sorted iterators into a single sorted iterator using a heap queue.

    Parameters:
    *sorted_inputs (Iterator[int]): One or more iterators of sorted integers.

    Returns:
    Iterator[int]: A single iterator that yields all elements in sorted order.
    """
    # Create a min-heap to store tuples of (current_value, iterator_index, iterator)
    heap = []

    # Initialize the heap with the first element from each iterator
    for iterator_index, iterator in enumerate(sorted_inputs):
        try:
            first_element = next(iterator)
            heapq.heappush(heap, (first_element, iterator_index, iterator))
        except StopIteration:
            # If an iterator is empty, skip it
            continue

    # Process the heap until it's empty
    while heap:
        # Pop the smallest element from the heap
        current_value, iterator_index, iterator = heapq.heappop(heap)
        yield current_value

        # Push the next element from the same iterator into the heap
        try:
            next_element = next(iterator)
            heapq.heappush(heap, (next_element, iterator_index, iterator))
        except StopIteration:
            # If the iterator is exhausted, do nothing
            continue

# Example usage
if __name__ == "__main__":
    # Define some sorted iterators
    sorted_input1 = iter([1, 3, 5, 7])
    sorted_input2 = iter([2, 4, 6, 8])
    sorted_input3 = iter([0, 9, 10])

    # Merge the iterators
    merged_iterator = merge_sorted_inputs(sorted_input1, sorted_input2, sorted_input3)

    # Print the merged result
    print("Merged sorted output:")
    for num in merged_iterator:
        print(num, end=" ")


if __name__ == "__main__":
    pass
