import json
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import math
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
from sklearn.linear_model import LogisticRegression
import numpy as np
from sklearn.pipeline import Pipeline
import os
from collections import Counter


def string_to_tuple(input_str):
    """
    Convert a string of comma-separated numbers into a tuple of integers.
    :param input_str: The string to convert
    :return: A tuple of integers
    """
    # Split the string by commas and strip whitespace
    elements = [int(x.strip()) for x in input_str.split(',')]
    # Convert the list to a tuple
    return tuple(elements)

def calculate_cube_volume(side_length):
    """
    Calculate the volume of a cube using a different approach.
    :param side_length: The length of one side of the cube
    :return: The volume of the cube
    """
    return side_length ** 3

def verify_concatenation(s1, s2):
    """
    Check if s1 is a concatenation of s2.
    :param s1: The first string
    :param s2: The second string
    :return: True if s1 is a concatenation of s2, otherwise False
    """
    if len(s1) % len(s2) != 0:
        return False
    repeated_s2 = s2 * (len(s1) // len(s2))
    return s1 == repeated_s2

def count_unique_sublists(input_list):
    """
    Count the occurrences of unique sublists in a given list.
    :param input_list: A list of sublists
    :return: A dictionary with unique sublists as keys and their counts as values
    """
    count_dict = {}
    for sublist in input_list:
        key = tuple(sublist)
        if key in count_dict:
            count_dict[key] += 1
        else:
            count_dict[key] = 1
    return count_dict

def sum_prime_divisors(n):
    """
    Calculate the sum of prime divisors for all numbers up to n.
    :param n: The upper limit to calculate the sum of prime divisors for.
    :return: The sum of prime divisors for the number n.
    """
    def is_prime(num):
        if num < 2:
            return False
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                return False
        return True

    prime_divisors_sum = 0
    for i in range(2, n + 1):
        if n % i == 0 and is_prime(i):
            prime_divisors_sum += i
    return prime_divisors_sum

def find_min_product(pairs):
    """
    Find the minimum absolute product of pairs in a list of tuples.
    :param pairs: List of tuples containing pairs of numbers
    :return: The minimum absolute product
    """
    min_product = float('inf')  # Initialize with infinity
    for a, b in pairs:
        product = abs(a * b)
        if product < min_product:
            min_product = product
    return min_product

def count_char_in_string(s, c):
    """
    Count the occurrences of character 'c' in string 's'.
    :param s: The string to search in
    :param c: The character to count
    :return: The number of occurrences of 'c' in 's'
    """
    return sum(1 for char in s if char == c)

def find_first_odd(numbers):
    """
    Find the first odd number in a list.
    :param numbers: List of integers to search through
    :return: The first odd number, or -1 if no odd number is found
    """
    for number in numbers:
        if number % 2 == 1:
            return number
    return -1

def sum_Square(n):
    """
    Check if a number can be expressed as the sum of squares of two integers.
    :param n: The number to check
    :return: True if such a pair exists, False otherwise
    """
    from math import isqrt
    for i in range(isqrt(n) + 1):
        remainder = n - i * i
        if remainder < 0:
            continue
        j = isqrt(remainder)
        if j * j == remainder:
            return True
    return False

def square_perimeter(side_length):
    """
    Calculate the perimeter of a square using a different approach.
    :param side_length: The length of one side of the square
    :return: The perimeter of the square
    """
    return sum([side_length for _ in range(4)])

def power(base, exponent):
    """
    Calculate the power of a number using an iterative approach.
    :param base: The base number
    :param exponent: The exponent
    :return: The result of base raised to the power of exponent
    """
    if exponent == 0:
        return 1
    if base == 0:
        return 0
    result = 1
    for _ in range(exponent):
        result *= base
    return result

def max_sum_increasing_subsequence(sequence, length):
    """
    Calculate the maximum sum of an increasing subsequence in the given sequence.
    :param sequence: The input sequence of numbers
    :param length: The length of the sequence
    :return: The maximum sum of an increasing subsequence
    """
    # Initialize a list to store the maximum sum at each index
    dp = sequence.copy()
    
    # Iterate through the sequence to update the dp list
    for i in range(1, length):
        for j in range(i):
            if sequence[i] > sequence[j] and dp[i] < dp[j] + sequence[i]:
                dp[i] = dp[j] + sequence[i]
    
    # Find and return the maximum value in the dp list
    return max(dp)

def compute_gcd(a, b):
    """
    Calculate the greatest common divisor (GCD) of two numbers using the Euclidean algorithm.
    :param a: First number
    :param b: Second number
    :return: GCD of a and b
    """
    while b != 0:
        a, b = b, a % b
    return a


if __name__ == "__main__":
    pass
