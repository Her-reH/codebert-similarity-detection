from sklearn.pipeline import Pipeline
import joblib
from sklearn.linear_model import LogisticRegression
import numpy as np
from pathlib import Path
import math
import random
from collections import Counter
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier


def get_equal(Input, k):
    if find_equal_tuple(Input, k) == 1:
        return ("All tuples have same length")
    else:
        return ("All tuples do not have same length")

def find_equal_tuple(Input, k):
    flag = 1
    for tuple in Input:
        if len(tuple) != k:
            flag = 0
            break
    return flag

def cummulative_sum(test_list):
    # Calculate the sum of all elements in the nested lists
    total = 0
    for sublist in test_list:
        total += sum(sublist)
    return total

def extract_unique(test_dict):
    # Flatten the values into a set to ensure uniqueness
    flattened_values = {ele for val in test_dict.values() for ele in val}
    # Sort the unique elements and convert to a list
    res = sorted(flattened_values)
    return res

def count_reverse_pairs(test_list):
    # Initialize a counter for reverse pairs
    reverse_pair_count = 0
    
    # Iterate through the list to find reverse pairs
    for idx in range(len(test_list)):
        for idxn in range(idx, len(test_list)):
            # Check if the current element is the reverse of the other
            if test_list[idxn] == ''.join(reversed(test_list[idx])):
                reverse_pair_count += 1
    
    # Return the count as a string
    return str(reverse_pair_count)

def sort_mixed_list(mixed_list):
    str_part = sorted([i for i in mixed_list if type(i) is str])
    int_part = sorted([i for i in mixed_list if type(i) is int])
    return int_part + str_part

import math

def round_up(a, digits):
    n = 10 ** -digits
    scaled_value = a / n
    rounded_value = math.ceil(scaled_value)
    final_value = rounded_value * n
    return round(final_value, digits)

def check(arr, n):
    g = 0
    for i in range(1, n):
        if arr[i] - arr[i - 1] < 0:
            g = 1
        if arr[i] - arr[i - 1] > 0 and g == 1:
            return False
    return True

def swap_List(newList):
    size = len(newList)
    # Store the last element in a temporary variable
    last_element = newList[size - 1]
    # Swap the first and last elements
    newList[size - 1] = newList[0]
    newList[0] = last_element
    return newList

def overlapping(list1, list2):
    # Calculate lengths of both lists
    len1 = 0
    len2 = 0
    for item in list1:
        len1 += 1
    for item in list2:
        len2 += 1

    # Check for overlapping elements
    for j in range(len2):
        for i in range(len1):
            if list1[i] == list2[j]:
                return 1
    return 0

def parabola_focus(a, b, c):
    x_coord = -b / (2 * a)
    y_coord = (4 * a * c - b * b + 1) / (4 * a)
    focus = (x_coord, y_coord)
    return focus

import re

def check_substring(string, sample):
    if sample not in string:
        return "entered string isn't a substring"
    
    pattern = "\A" + sample
    match = re.search(pattern, string)
    
    if match:
        return "string starts with the given substring"
    else:
        return "string doesn't start with the given substring"

from array import array

def positive_count(nums):
    n1 = 0
    n = len(nums)
    
    for x in nums:
        if x > 0:
            n1 += 1
    
    return round(n1 / n, 2)

def count_integer(list1):
    ctr = 0
    for element in list1:
        if type(element) == int:
            ctr += 1
    return ctr

import math

def area_tetrahedron(side):
    # Calculate the area of a tetrahedron
    squared_side = side ** 2
    area = math.sqrt(3) * squared_side
    return area

def max_occurrences(nums):
    result = nums[0]
    max_val = 0
    
    for i in nums:
        occu = nums.count(i)
        if occu > max_val:
            result = i
            max_val = occu
            
    return result

import math

def haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the great-circle distance between two points on the Earth's surface
    using the Haversine formula.

    Parameters:
    lat1 (float): Latitude of the first point in degrees.
    lon1 (float): Longitude of the first point in degrees.
    lat2 (float): Latitude of the second point in degrees.
    lon2 (float): Longitude of the second point in degrees.

    Returns:
    float: Distance between the two points in kilometers.
    """
    # Convert latitude and longitude from degrees to radians
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])

    # Haversine formula
    dlat = lat2 - lat1  # Difference in latitude
    dlon = lon2 - lon1  # Difference in longitude
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))  # Angular distance in radians

    # Earth's radius in kilometers (mean radius = 6371 km)
    radius = 6371.0

    # Calculate the distance
    distance = radius * c
    return distance

# Example usage
if __name__ == "__main__":
    # Test cases
    point1 = (52.2296756, 21.0122287)  # Warsaw, Poland
    point2 = (41.8919300, 12.5113300)  # Rome, Italy
    point3 = (40.712776, -74.005974)   # New York, USA
    point4 = (34.052235, -118.243683)  # Los Angeles, USA

    # Calculate distances
    distance1 = haversine(*point1, *point2)
    distance2 = haversine(*point3, *point4)

    # Print results
    print(f"Distance between Warsaw and Rome: {distance1:.2f} km")
    print(f"Distance between New York and Los Angeles: {distance2:.2f} km")

import re

def find_adverbs(sentence: str) -> list[tuple[str, int, int]]:
    """
    Find all adverbs and their positions in a given sentence.

    Adverbs are typically words ending with 'ly' (e.g., quickly, slowly).
    This function identifies such words and returns their text, start, and end positions.

    Parameters:
    sentence (str): The input sentence to search for adverbs.

    Returns:
    list[tuple[str, int, int]]: A list of tuples, where each tuple contains:
                                - The adverb text
                                - The start position of the adverb in the sentence
                                - The end position of the adverb in the sentence
    """
    # Handle edge case: empty sentence
    if not sentence:
        return []

    # Use regex to find all words ending with 'ly' (case-insensitive)
    adverb_pattern = r'\b\w+ly\b'
    matches = re.finditer(adverb_pattern, sentence, re.IGNORECASE)

    # Extract the adverb text and its start/end positions
    adverbs = [(match.group(), match.start(), match.end()) for match in matches]

    return adverbs

# Example usage
if __name__ == "__main__":
    test_sentences = [
        "She quickly ran to the store.",  # Normal case
        "He spoke very softly and carefully.",  # Multiple adverbs
        "The cat slept soundly.",  # Single adverb
        "This is not an adverb.",  # No adverbs
        "",  # Empty sentence
        "The word 'friendly' is not an adverb."  # Edge case: 'friendly' is not an adverb
    ]

    for sentence in test_sentences:
        result = find_adverbs(sentence)
        print(f"Sentence: {sentence}")
        print(f"Adverbs found: {result}")
        print("---")


if __name__ == "__main__":
    pass
