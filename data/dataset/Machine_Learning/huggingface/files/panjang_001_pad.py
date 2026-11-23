from collections import Counter
from sklearn.preprocessing import StandardScaler
from pathlib import Path
import sys
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
import matplotlib.pyplot as plt
from sklearn.pipeline import Pipeline


def calculate_profit(cost, sale):
    return cost - sale if cost > sale else None

from collections import Counter

def count_frequency(input_tuple):
    frequency_map = Counter(input_tuple)
    return str(dict(frequency_map))

def count_matching_triplets(list1, list2, list3):
    count = 0
    for i in range(len(list1)):
        if list1[i] == list2[i] == list3[i]:
            count += 1
    return count

def count_min_frequency(n, arr):
    min_val = min(arr)  # Find the smallest value in the array
    return arr.count(min_val)  # Count the frequency of the smallest value

def Check_Solution(a, b, c):
    discriminant = (b ** 2) - (4 * a * c)
    if discriminant > 0:
        return "2 solutions"
    if discriminant == 0:
        return "1 solution"
    return "No solutions"

def calculate_odd_sum(n):
    count = (n + 1) // 2
    total = count ** 2
    return total

def sum_between_range(start, end):
    return calculate_odd_sum(end) - calculate_odd_sum(start - 1)

def min_Swaps(s1, s2):
    mismatch_count = 0
    i = 0
    while i < len(s1):
        if s1[i] != s2[i]:
            mismatch_count += 1
        i += 1
    return (mismatch_count // 2) if mismatch_count % 2 == 0 else "Not Possible"

def calculate_odd_length_sum(array):
    total_sum = 0
    array_length = len(array)
    i = 0
    while i < array_length:
        total_sum += ((((i + 1) * (array_length - i) + 1) // 2) * array[i])
        i += 1
    return total_sum

def retrieve_element(sequence, position):
    return sequence[position]

def find_second_minimum(nums):
    if len(nums) < 2:
        return None
    if len(nums) == 2 and nums[0] == nums[1]:
        return None
    unique_nums = list(set(nums))
    unique_nums.sort()
    return unique_nums[1]

def extract_rear(test_tuple):
    res = []
    for sub in test_tuple:
        res.append(sub[-1])
    return tuple(res)

def divisor(n):
    count = 0
    for i in range(1, n + 1):
        if n % i == 0:
            count += 1
    return count

def reverse_Array_Upto_K(arr, k):
    """
    Reverse the array up to the k-th index.
    :param arr: The input array
    :param k: The index up to which the array is reversed
    :return: The modified array
    """
    reversed_part = arr[:k][::-1]
    remaining_part = arr[k:]
    return reversed_part + remaining_part

import math

def calculate_cone_volume(radius, height):
    return (math.pi * radius ** 2 * height) / 3

def is_abundant(n):
    total = 0
    for i in range(1, n):
        if n % i == 0:
            total += i
    return total > n

def count_rotations(arr):
    start, end = 0, len(arr) - 1
    while start <= end:
        if arr[start] <= arr[end]:
            return start
        middle = (start + end) // 2
        next_elem = (middle + 1) % len(arr)
        prev_elem = (middle - 1 + len(arr)) % len(arr)
        if arr[middle] <= arr[next_elem] and arr[middle] <= arr[prev_elem]:
            return middle
        if arr[middle] <= arr[end]:
            end = middle - 1
        else:
            start = middle + 1
    return -1

def has_31_days(month: str) -> bool:
    """
    Check if the given month contains 31 days.

    Parameters:
    month (str): The name of the month (case-insensitive).

    Returns:
    bool: True if the month has 31 days, False otherwise.
    """
    # List of months with 31 days
    months_with_31_days = {
        "january", "march", "may", "july", "august", "october", "december"
    }

    # Convert the input month to lowercase for case-insensitive comparison
    month_lower = month.lower()

    # Check if the month is in the set of months with 31 days
    return month_lower in months_with_31_days

# Example usage
if __name__ == "__main__":
    # Test cases
    test_months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]

    for month in test_months:
        result = has_31_days(month)
        print(f"{month}: {'Yes' if result else 'No'}")

def print_positive_numbers(numbers: list) -> None:
    """
    Prints all positive numbers in a given list.

    Parameters:
    numbers (list): A list of integers or floats.

    Returns:
    None: This function only prints the positive numbers.
    """
    # Handle edge case: empty list
    if not numbers:
        print("The list is empty.")
        return

    # Iterate through the list and print positive numbers
    positive_numbers = [num for num in numbers if num > 0]

    if positive_numbers:
        print("Positive numbers in the list:")
        for num in positive_numbers:
            print(num)
    else:
        print("There are no positive numbers in the list.")

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [3, -1, 5, 0, -7, 4, 2],  # Mixed positive, negative, and zero
        [],                       # Empty list
        [-1, -2, -3],             # All negative numbers
        [0, 0, 0],                # All zeros
        [1.5, 2.3, -4.7, 0, 6.1], # Floats and integers
        [42]                      # Single positive number
    ]

    for test in test_cases:
        print(f"Input: {test}")
        print_positive_numbers(test)
        print("---")

def generate_lucky_numbers(n: int) -> list[int]:
    """
    Generate the first n lucky numbers.

    Parameters:
    n (int): The number of lucky numbers to generate.

    Returns:
    list[int]: A list of the first n lucky numbers.
    """
    if n <= 0:
        return []  # Handle edge case for invalid input

    # Initialize the list of natural numbers
    numbers = list(range(1, n * 10))  # Use a reasonable upper limit
    lucky_numbers = []

    # Start with the second number (position 2)
    k = 1  # Index for the sieve process

    while len(lucky_numbers) < n and k < len(numbers):
        # The current lucky number is numbers[k]
        lucky_number = numbers[k]
        lucky_numbers.append(lucky_number)

        # Remove every k-th number from the list
        step = lucky_number
        i = step - 1  # Start at the first number to remove
        while i < len(numbers):
            numbers.pop(i)
            i += step - 1  # Adjust for the removed element

        # Move to the next lucky number
        k += 1

    return lucky_numbers[:n]  # Return only the first n lucky numbers


# Example usage
if __name__ == "__main__":
    n = 10
    print(f"The first {n} lucky numbers are: {generate_lucky_numbers(n)}")


if __name__ == "__main__":
    pass
