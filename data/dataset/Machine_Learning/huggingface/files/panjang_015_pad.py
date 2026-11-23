import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import random
from sklearn.model_selection import train_test_split
from collections import Counter
import numpy as np


def binomial_coefficient(n, k):
    """
    Calculate the binomial coefficient using a mathematical formula.
    :param n: Total number of items
    :param k: Number of items to choose
    :return: Binomial coefficient C(n, k)
    """
    from math import comb
    return comb(n, k)

def lobb_number(n, m):
    """
    Calculate the Lobb number using a direct mathematical formula.
    :param n: Parameter n in the Lobb number formula
    :param m: Parameter m in the Lobb number formula
    :return: Lobb number L(n, m)
    """
    return ((2 * m + 1) * binomial_coefficient(2 * n, m + n)) / (m + n + 1)

from collections import Counter

def count_zeros(numbers):
    """
    Calculate the proportion of zeros in a list of numbers.
    :param numbers: List of numbers to analyze
    :return: Proportion of zeros rounded to 2 decimal places
    """
    zero_frequency = Counter(numbers).get(0, 0)
    total_numbers = len(numbers)
    return round(zero_frequency / total_numbers, 2)

def is_month_with_30_days(month):
    """
    Check if the given month has 30 days.
    :param month: The name of the month
    :return: True if the month has 30 days, otherwise False
    """
    months_with_30_days = {"April", "June", "September", "November"}
    return month in months_with_30_days

def is_palindrome(number):
    """
    Check if a number is a palindrome by comparing it to its reverse.
    :param number: The number to check
    :return: True if the number is a palindrome, False otherwise
    """
    return str(number) == str(number)[::-1]

def largest_palindrome(arr, size):
    """
    Find the largest palindrome in a sorted array.
    :param arr: The array of numbers
    :param size: The size of the array
    :return: The largest palindrome in the array, or -1 if none exists
    """
    # Sort the array in descending order
    arr.sort(reverse=True)
    # Iterate through the array to find the largest palindrome
    for num in arr:
        if is_palindrome(num):
            return num
    return -1

def compare_lists(list_a, list_b):
    """
    Check if two lists are identical by comparing their elements.
    :param list_a: First list to compare
    :param list_b: Second list to compare
    :return: True if lists are identical, False otherwise
    """
    if len(list_a) != len(list_b):
        return False
    for i in range(len(list_a)):
        if list_a[i] != list_b[i]:
            return False
    return True

def smallest_multiple(n):
    """
    Find the smallest number divisible by all integers from 1 to n.
    :param n: The upper limit of the range
    :return: The smallest multiple
    """
    def gcd(a, b):
        """Calculate the greatest common divisor of two numbers."""
        while b:
            a, b = b, a % b
        return a

    def lcm(a, b):
        """Calculate the least common multiple of two numbers."""
        return a * b // gcd(a, b)

    result = 1
    for i in range(1, n + 1):
        result = lcm(result, i)
    return result

def are_ends_equal(substring):
    return substring[0] == substring[-1]

def count_substrings_with_equal_ends(s):
    count = 0
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            if are_ends_equal(s[i:j]):
                count += 1
    return count

def has_odd_length_word(text):
    """
    Check if any word in the given text has an odd length.
    :param text: The input string to check
    :return: True if any word has an odd length, otherwise False
    """
    words = text.split()
    return any(len(word) % 2 == 1 for word in words)

def find_first_repeated_char(s):
    """
    Find the first repeated character in a string using a set for tracking.
    :param s: The input string to check
    :return: The first repeated character or "None" if no repetition
    """
    seen = set()
    for char in s:
        if char in seen:
            return char
        seen.add(char)
    return "None"

def find_max_subarray(arr):
    """
    Find the maximum subarray sum and its length using a divide-and-conquer approach.
    :param arr: List of integers
    :return: Length of the maximum subarray
    """
    def cross_sum(left, mid, right):
        left_sum = -float('inf')
        total = 0
        for i in range(mid, left - 1, -1):
            total += arr[i]
            if total > left_sum:
                left_sum = total
                start = i
        right_sum = -float('inf')
        total = 0
        for i in range(mid + 1, right + 1):
            total += arr[i]
            if total > right_sum:
                right_sum = total
                end = i
        return left_sum + right_sum, start, end

    def helper(left, right):
        if left == right:
            return arr[left], left, right
        mid = (left + right) // 2
        left_sum, left_start, left_end = helper(left, mid)
        right_sum, right_start, right_end = helper(mid + 1, right)
        cross_total, cross_start, cross_end = cross_sum(left, mid, right)
        if left_sum >= right_sum and left_sum >= cross_total:
            return left_sum, left_start, left_end
        elif right_sum >= left_sum and right_sum >= cross_total:
            return right_sum, right_start, right_end
        else:
            return cross_total, cross_start, cross_end

    max_sum, start, end = helper(0, len(arr) - 1)
    return end - start + 1

def are_bits_unset_in_range(number, start, end):
    """
    Check if all bits are unset (0) in the specified range of a given number.
    
    :param number: The integer number to check the bits of.
    :param start: The starting index of the range (inclusive).
    :param end: The ending index of the range (inclusive).
    :return: True if all bits in the range are unset, False otherwise.
    """
    # Validate the input range
    if start < 0 or end < 0:
        raise ValueError("Start and end indices must be non-negative.")
    if start > end:
        raise ValueError("Start index must not be greater than end index.")

    # Create a bitmask with all bits set to 1 in the specified range
    # (1 << (end + 1)) - 1 creates a mask with bits set from 0 to end
    # (1 << start) - 1 creates a mask with bits set from 0 to start - 1
    # The difference gives us a mask with bits set from start to end
    mask = ((1 << (end + 1)) - 1) ^ ((1 << start) - 1)

    # Perform bitwise AND with the mask to isolate the bits in the specified range
    bits_in_range = number & mask

    # Check if the result is zero, meaning all bits in that range are unset
    return bits_in_range == 0

def main():
    # Example usage
    number = 10  # Binary representation: 1010
    start = 1
    end = 2

    # Check if all bits in the range [start, end] are unset
    result = are_bits_unset_in_range(number, start, end)
    print(f"Are all bits unset in the range [{start}, {end}] for {number}? {result}")

if __name__ == "__main__":
    main()

import heapq

def nth_super_ugly_number(n: int, primes: list[int]) -> int:
    """
    Find the nth super ugly number using a heap queue algorithm.

    Parameters:
    n (int): The position of the super ugly number to find (1-based index).
    primes (list[int]): A list of prime numbers to generate super ugly numbers.

    Returns:
    int: The nth super ugly number.

    Raises:
    ValueError: If n is less than 1 or primes is empty.
    """
    # Edge case handling
    if n < 1:
        raise ValueError("n must be at least 1.")
    if not primes:
        raise ValueError("primes list cannot be empty.")

    # Initialize a min-heap with the first super ugly number (1)
    heap = [1]
    # Use a set to track numbers already added to the heap to avoid duplicates
    seen = {1}

    # Iterate to find the nth super ugly number
    for _ in range(n):
        # Pop the smallest number from the heap
        current_ugly = heapq.heappop(heap)
        # Generate new super ugly numbers by multiplying with each prime
        for prime in primes:
            new_ugly = current_ugly * prime
            if new_ugly not in seen:
                seen.add(new_ugly)
                heapq.heappush(heap, new_ugly)

    # The nth super ugly number is the last one popped from the heap
    return current_ugly

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (12, [2, 7, 13, 19]),  # Expected output: 32
        (1, [2, 3, 5]),        # Expected output: 1
        (10, [3, 5, 7, 11]),   # Expected output: 21
        (5, [2]),              # Expected output: 8
    ]

    for n, primes in test_cases:
        result = nth_super_ugly_number(n, primes)
        print(f"n = {n}, primes = {primes} => nth super ugly number = {result}")


if __name__ == "__main__":
    pass
