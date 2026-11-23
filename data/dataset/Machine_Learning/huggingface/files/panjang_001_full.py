import sys
from sklearn.pipeline import Pipeline
from pathlib import Path
from sklearn.neighbors import KNeighborsClassifier
from collections import Counter
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def calculate_profit(cost, revenue):
    """
    Calculate the profit or loss based on cost and revenue.
    :param cost: The actual cost of the item
    :param revenue: The sale amount of the item
    :return: The profit amount if revenue > cost, otherwise None
    """
    return revenue - cost if revenue > cost else None

from collections import Counter

def count_frequency(input_tuple):
    """
    Calculate the frequency of elements in a tuple using Counter.
    :param input_tuple: The tuple to analyze
    :return: A string representation of the frequency dictionary
    """
    frequency = Counter(input_tuple)
    return str(dict(frequency))

def count_matching_triplets(arr1, arr2, arr3):
    """
    Count the number of positions where all three lists have the same element.
    :param arr1: First list of elements
    :param arr2: Second list of elements
    :param arr3: Third list of elements
    :return: Number of matching triplets
    """
    count = 0
    for i in range(len(arr1)):
        if arr1[i] == arr2[i] and arr2[i] == arr3[i]:
            count += 1
    return count

def count_min_frequency(n, arr):
    """
    Count the frequency of the smallest element in the array.
    :param n: The size of the array
    :param arr: The array of integers
    :return: The frequency of the smallest element
    """
    min_val = min(arr)  # Find the smallest element in the array
    return arr.count(min_val)  # Count its frequency

def Determine_Roots(a, b, c):
    """
    Determines the number of real solutions for a quadratic equation.
    :param a: Coefficient of x^2
    :param b: Coefficient of x
    :param c: Constant term
    :return: String indicating the number of solutions
    """
    discriminant = (b ** 2) - (4 * a * c)
    if discriminant > 0:
        return "Two distinct real solutions"
    elif discriminant == 0:
        return "Exactly one real solution"
    else:
        return "No real solutions"

def calculate_odd_sum(n):
    """
    Calculate the sum of the first n odd numbers using a mathematical formula.
    :param n: The number of odd terms to sum
    :return: The sum of the first n odd numbers
    """
    return n ** 2

def sum_in_range(start, end):
    """
    Calculate the sum of odd numbers in a given range [start, end].
    :param start: The starting number of the range
    :param end: The ending number of the range
    :return: The sum of odd numbers in the range
    """
    # Calculate the number of odd terms up to 'end' and 'start - 1'
    odd_terms_end = (end + 1) // 2
    odd_terms_start = (start) // 2

    # Use the formula to calculate the sum of odd numbers
    sum_end = calculate_odd_sum(odd_terms_end)
    sum_start = calculate_odd_sum(odd_terms_start)

    return sum_end - sum_start

def swap_count(s1, s2):
    """
    Calculate the minimum number of swaps required to transform s1 into s2.
    :param s1: The first string
    :param s2: The second string
    :return: The number of swaps or "Not Possible" if transformation is not feasible
    """
    mismatch_indices = [i for i in range(len(s1)) if s1[i] != s2[i]]
    if len(mismatch_indices) % 2 != 0:
        return "Not Possible"
    return len(mismatch_indices) // 2

def calculate_odd_length_sum(array):
    """
    Calculate the sum of elements in an array weighted by their positions in odd-length subarrays.
    :param array: The input array
    :return: The calculated sum
    """
    total_sum = 0
    array_length = len(array)
    
    for index in range(array_length):
        # Calculate the number of odd-length subarrays where the current element appears
        subarrays_count = (index + 1) * (array_length - index)
        odd_subarrays = (subarrays_count + 1) // 2
        
        # Add the weighted contribution of the current element to the total sum
        total_sum += odd_subarrays * array[index]
    
    return total_sum

def retrieve_element(sequence, position):
    """
    Retrieve an element from a sequence at a specified position.
    :param sequence: The sequence (e.g., tuple, list) to retrieve from
    :param position: The index of the element to retrieve
    :return: The element at the specified position
    """
    return sequence.__getitem__(position)

def find_second_minimum(nums):
    """
    Find the second smallest unique number in a list.
    :param nums: List of numbers
    :return: The second smallest unique number, or None if not found
    """
    if len(nums) < 2:
        return None
    
    unique_nums = list(set(nums))  # Remove duplicates
    unique_nums.sort()  # Sort the unique numbers
    
    if len(unique_nums) < 2:
        return None
    
    return unique_nums[1]

def extract_last_elements(input_tuple):
    """
    Extracts the last element from each sub-tuple in the given tuple.
    :param input_tuple: The tuple containing sub-tuples
    :return: A list of the last elements from each sub-tuple
    """
    result = []
    for sub_tuple in input_tuple:
        if len(sub_tuple) > 0:
            result.append(sub_tuple[-1])
    return result

def count_divisors(num):
    """
    Count the number of divisors of a given number.
    :param num: The number to count divisors for
    :return: The count of divisors
    """
    divisor_count = 0
    for i in range(1, num + 1):
        if num % i == 0:
            divisor_count += 1
    return divisor_count

def reverse_Array_Upto_K(input_array, k):
    """
    Reverse the elements of the array up to the k-th index.
    :param input_array: The input array to be modified
    :param k: The index up to which the array is reversed
    :return: The modified array with elements reversed up to k
    """
    # Reverse the first k elements
    reversed_part = input_array[:k][::-1]
    # Keep the remaining elements unchanged
    unchanged_part = input_array[k:]
    # Combine the reversed and unchanged parts
    return reversed_part + unchanged_part

import math

def calculate_cone_volume(radius, height):
    """
    Calculate the volume of a cone using a different approach.
    :param radius: The radius of the cone's base
    :param height: The height of the cone
    :return: The volume of the cone
    """
    base_area = math.pi * (radius ** 2)
    volume = (base_area * height) / 3
    return volume

def is_abundant(number):
    """
    Check if a number is abundant by calculating the sum of its proper divisors.
    :param number: The number to check
    :return: True if the number is abundant, False otherwise
    """
    def get_proper_divisors(num):
        divisors = set()
        for i in range(1, int(num**0.5) + 1):
            if num % i == 0:
                divisors.add(i)
                if i != 1 and i != num // i:
                    divisors.add(num // i)
        return divisors

    divisor_sum = sum(get_proper_divisors(number))
    return divisor_sum > number

def count_rotations(arr):
    """
    Find the number of rotations in a sorted rotated array.
    :param arr: The rotated sorted array
    :return: The index of the smallest element (rotation count)
    """
    def find_min_index(arr, low, high):
        if high < low:
            return 0
        if high == low:
            return low
        mid = (low + high) // 2
        if mid < high and arr[mid] > arr[mid + 1]:
            return mid + 1
        if mid > low and arr[mid] < arr[mid - 1]:
            return mid
        if arr[high] > arr[mid]:
            return find_min_index(arr, low, mid - 1)
        return find_min_index(arr, mid + 1, high)

    return find_min_index(arr, 0, len(arr) - 1)


if __name__ == "__main__":
    pass
