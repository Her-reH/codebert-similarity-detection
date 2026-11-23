import sys
import joblib
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
import json
from collections import Counter


import bisect

def right_insertion(a, x):
    # Calculate the insertion point for x in a to maintain order
    insertion_point = bisect.bisect_right(a, x)
    # Return the calculated insertion point
    return insertion_point

def lcm(x, y):
    # Determine the larger of the two numbers
    z = max(x, y)
    
    # Iterate to find the least common multiple
    while True:
        # Check if z is divisible by both x and y
        if z % x == 0 and z % y == 0:
            return z
        # Increment z to check the next number
        z += 1

def min_length(list1):
    # Find the minimum length of the elements in the list
    min_list = min((x) for x in list1)
    min_length = min(len(x) for x in list1)
    return (min_length, min_list)

def extract_column(list1, n):
    result = []
    for i in list1:
        result.append(i.pop(n))
    return result

def len_log(list1):
    max_length = len(list1[0])
    for item in list1:
        current_length = len(item)
        if current_length > max_length:
            max_length = current_length
    return max_length

import math

def get_sum(n):
    sum_total = 0
    i = 1
    sqrt_n = math.sqrt(n)
    
    while i <= sqrt_n:
        if n % i == 0:
            quotient = n / i
            if quotient == i:
                sum_total += i
            else:
                sum_total += i
                sum_total += quotient
        i += 1
    
    sum_total -= n
    return sum_total

def check_abundant(n):
    return get_sum(n) > n

def index_multiplication(test_tup1, test_tup2):
    # Initialize an empty list to store the result
    result = []
    
    # Iterate through each pair of tuples from test_tup1 and test_tup2
    for tup1, tup2 in zip(test_tup1, test_tup2):
        # Create a temporary list to store the multiplied values
        temp = []
        # Multiply corresponding elements and append to the temporary list
        for a, b in zip(tup1, tup2):
            temp.append(a * b)
        # Convert the temporary list to a tuple and append to the result
        result.append(tuple(temp))
    
    # Convert the final result to a tuple and return
    return tuple(result)

def tup_string(tup1):
    # Join the tuple elements into a string
    concatenated = ''.join(tup1)
    # Return the concatenated string
    return concatenated

def sort_list_last(tuples):
    def last(n):
        return n[-1]
    return sorted(tuples, key=last)

import cmath

def convert(numbers):
    # Calculate the polar form of the complex number
    polar_form = cmath.polar(numbers)
    # Return the result
    return polar_form

def odd_bit_set_number(n):
    temp = n
    res = 0
    count = 0
    while temp > 0:
        if count % 2 == 0:
            res |= (1 << count)
        temp >>= 1
        count += 1
    return n | res

import re

def text_match(text):
    patterns = '^[a-z]+_[a-z]+$'
    match_result = re.search(patterns, text)
    
    if match_result:
        return 'Found a match!'
    else:
        return 'Not matched!'

import re

def occurance_substring(text, pattern):
    matches = re.finditer(pattern, text)
    for match in matches:
        start_index = match.start()
        end_index = match.end()
        substring = text[start_index:end_index]
        return substring, start_index, end_index

import math

def get_First_Set_Bit_Pos(n):
    bit_mask = n & -n
    log_value = math.log2(bit_mask)
    return log_value + 1

def find_missing(ar, N):
    l = 0
    r = N - 1
    while l <= r:
        mid = int((l + r) / 2)
        if ar[mid] != mid + 1:
            if ar[mid - 1] == mid:
                return mid + 1
            else:
                r = mid - 1
        else:
            l = mid + 1
    return -1

import collections as ct

def merge_dictionaries_three(dict1, dict2, dict3):
    # Create a ChainMap with the dictionaries in a different order
    combined = ct.ChainMap(dict3, dict2, dict1, {})
    # Convert the ChainMap to a regular dictionary
    merged_dict = dict(combined)
    return merged_dict

def div_of_nums(nums, m, n):
    # Filter the numbers divisible by both m and n
    divisible_numbers = []
    for x in nums:
        if x % m == 0 and x % n == 0:
            divisible_numbers.append(x)
    return divisible_numbers

def count_cubes(n, k):
    """
    Count the number of smaller cubes of size k that can fit into a larger cube of size n.

    Parameters:
    n (int): Size of the larger cube.
    k (int): Size of the smaller cube.

    Returns:
    int: The number of smaller cubes that can fit in the larger cube.
    """
    # Edge case: If either dimension is 0, or k is greater than n, return 0
    if n <= 0 or k <= 0 or k > n:
        return 0

    # Calculate how many smaller cubes fit along one dimension
    cubes_per_dimension = n // k
    
    # Total number of k-sized cubes in the n-sized cube is cubes_per_dimension cubed
    total_cubes = cubes_per_dimension ** 3
    
    return total_cubes

def main():
    # Example usage
    n = 6  # Size of the larger cube
    k = 2  # Size of the smaller cube
    result = count_cubes(n, k)
    print(f"The number of cubes of size {k} that can fit into a cube of size {n} is: {result}")

if __name__ == "__main__":
    main()

def count_pairs_with_difference(arr: list, k: int) -> int:
    """
    Count the number of distinct pairs in the array that have a difference of k.

    Parameters:
    arr (list): A list of integers.
    k (int): The target difference between pairs.

    Returns:
    int: The number of distinct pairs with a difference of k.
    """
    # Edge case: If the array is empty or has less than 2 elements, no pairs exist
    if not arr or len(arr) < 2:
        return 0

    # Use a set for O(1) lookups
    num_set = set(arr)
    count = 0

    # Iterate through each unique number in the set
    for num in num_set:
        # Check if (num + k) exists in the set to form a pair
        if (num + k) in num_set:
            count += 1

    return count

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 5, 3, 4, 2], 2),  # Expected: 3 (pairs: (1,3), (3,5), (2,4))
        ([1, 2, 3, 4, 5], 1),  # Expected: 4 (pairs: (1,2), (2,3), (3,4), (4,5))
        ([1, 1, 1, 1], 0),     # Expected: 1 (pair: (1,1))
        ([], 5),               # Expected: 0 (empty array)
        ([1], 5),              # Expected: 0 (single element)
        ([1, 5, 3, 4, 2], 10), # Expected: 0 (no pairs with difference 10)
    ]

    for arr, k in test_cases:
        result = count_pairs_with_difference(arr, k)
        print(f"Input: arr = {arr}, k = {k}")
        print(f"Number of distinct pairs with difference {k}: {result}")
        print("---")

def cube_sum(n: int) -> int:
    """
    Calculate the cube sum of the first n natural numbers.

    Parameters:
    n (int): The number of natural numbers to consider.

    Returns:
    int: The sum of the cubes of the first n natural numbers.

    Raises:
    ValueError: If n is not a positive integer.
    """
    # Edge case: Ensure n is a positive integer
    if not isinstance(n, int) or n <= 0:
        raise ValueError("n must be a positive integer.")

    # Calculate the cube sum using the formula: (n(n + 1)/2)^2
    sum_of_numbers = n * (n + 1) // 2  # Sum of first n natural numbers
    cube_sum_result = sum_of_numbers ** 2  # Square of the sum gives the cube sum

    return cube_sum_result


# Example usage and testing
if __name__ == "__main__":
    # Test cases
    test_cases = [
        1,  # Smallest input
        2,  # Simple case
        5,  # Moderate input
        10, # Larger input
        0,  # Edge case (invalid)
        -3, # Edge case (invalid)
        "abc" # Edge case (invalid)
    ]

    for n in test_cases:
        try:
            result = cube_sum(n)
            print(f"Cube sum of first {n} natural numbers: {result}")
        except ValueError as e:
            print(f"Error for input {n}: {e}")


if __name__ == "__main__":
    pass
