import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from collections import Counter
from pathlib import Path
import sys
import numpy as np
import math
from sklearn.ensemble import RandomForestClassifier
import json
import joblib
from sklearn.linear_model import LogisticRegression


def even_odd_digit_difference(number: int) -> int:
    """
    Calculate the difference between the sum of even digits and the sum of odd digits in a given number.

    Parameters:
    number (int): The input number to process.

    Returns:
    int: The difference between the sum of even digits and the sum of odd digits.
    """
    # Initialize sums for even and odd digits
    even_sum = 0
    odd_sum = 0

    # Convert the number to a string to iterate through each digit
    for digit in str(number):
        # Convert the digit back to an integer
        digit_int = int(digit)

        # Check if the digit is even or odd
        if digit_int % 2 == 0:
            even_sum += digit_int  # Add to even sum
        else:
            odd_sum += digit_int   # Add to odd sum

    # Return the difference between even and odd sums
    return even_sum - odd_sum


# Test cases to verify the function
if __name__ == "__main__":
    # Test case 1: Normal case
    print(even_odd_digit_difference(123456))  # Output: (2+4+6) - (1+3+5) = 12 - 9 = 3

    # Test case 2: All even digits
    print(even_odd_digit_difference(2468))    # Output: (2+4+6+8) - 0 = 20

    # Test case 3: All odd digits
    print(even_odd_digit_difference(13579))   # Output: 0 - (1+3+5+7+9) = -25

    # Test case 4: Single digit (even)
    print(even_odd_digit_difference(8))       # Output: 8 - 0 = 8

    # Test case 5: Single digit (odd)
    print(even_odd_digit_difference(7))       # Output: 0 - 7 = -7

    # Test case 6: Zero
    print(even_odd_digit_difference(0))       # Output: 0 - 0 = 0

import heapq
from collections import Counter

def top_k_frequent_elements(nums: list[int], k: int) -> list[int]:
    """
    Find the top k integers that occur most frequently in a list of sorted and distinct integers.

    Parameters:
    nums (list[int]): A list of sorted and distinct integers.
    k (int): The number of most frequent elements to return.

    Returns:
    list[int]: A list of the top k most frequent integers.
    """
    # Edge case: If the list is empty or k is invalid, return an empty list
    if not nums or k <= 0:
        return []

    # Count the frequency of each number using a Counter
    frequency_map = Counter(nums)

    # Use a min-heap to keep track of the top k frequent elements
    # The heap will store tuples of (frequency, number)
    min_heap = []

    for num, freq in frequency_map.items():
        # Push the current element into the heap
        heapq.heappush(min_heap, (freq, num))
        # If the heap size exceeds k, remove the smallest frequency element
        if len(min_heap) > k:
            heapq.heappop(min_heap)

    # Extract the numbers from the heap (they are stored as (frequency, number))
    result = [num for freq, num in min_heap]

    # Return the result in descending order of frequency
    return result[::-1]

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ([1, 1, 1, 2, 2, 3], 2),  # Expected: [1, 2]
        ([1], 1),                 # Expected: [1]
        ([1, 2, 3, 4, 5], 3),     # Expected: [1, 2, 3] (all frequencies are 1)
        ([], 2),                  # Expected: []
        ([1, 1, 2, 2, 3, 3, 3], 1) # Expected: [3]
    ]

    for nums, k in test_cases:
        result = top_k_frequent_elements(nums, k)
        print(f"Input: nums = {nums}, k = {k}")
        print(f"Top {k} frequent elements: {result}")
        print("---")


if __name__ == "__main__":
    pass
