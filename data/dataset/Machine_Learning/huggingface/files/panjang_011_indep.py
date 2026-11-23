from collections import Counter
import sys
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
import joblib


from collections import Counter

def find_element_frequency(list_of_lists):
    """
    Find the frequency of elements in a given list of lists using the collections module.

    Parameters:
    list_of_lists (list): A list containing sublists of elements.

    Returns:
    dict: A dictionary where keys are elements and values are their frequencies.
    """
    # Flatten the list of lists into a single list
    flattened_list = [item for sublist in list_of_lists for item in sublist]

    # Use Counter from the collections module to count element frequencies
    frequency_counter = Counter(flattened_list)

    # Convert the Counter object to a regular dictionary for better readability
    frequency_dict = dict(frequency_counter)

    return frequency_dict

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        [[1, 2, 3], [2, 3, 4], [3, 4, 5]],  # Normal case
        [[], [1, 2], [1, 2]],               # Empty sublist
        [[1, 1, 1], [1, 1]],                # All elements are the same
        [[], []],                           # All sublists are empty
        [[1], [2], [3]]                     # Single-element sublists
    ]

    for test in test_cases:
        result = find_element_frequency(test)
        print(f"Input: {test}")
        print(f"Element Frequencies: {result}")
        print("---")

def find_anagrams(target: str, word_list: list) -> list:
    """
    Find all anagrams of a target string in a given list of strings.

    Parameters:
    target (str): The string to find anagrams for.
    word_list (list): A list of strings to search for anagrams.

    Returns:
    list: A list of strings that are anagrams of the target string.
    """
    # Edge case: If the target is empty or the word list is empty, return an empty list
    if not target or not word_list:
        return []

    # Normalize the target string by sorting its characters
    sorted_target = sorted(target.lower())

    # Use a lambda function to filter the word list
    # An anagram will have the same sorted characters as the target
    anagrams = list(filter(lambda word: sorted(word.lower()) == sorted_target, word_list))

    return anagrams

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        ("listen", ["enlist", "google", "inlets", "banana"]),  # Normal case
        ("", ["hello", "world"]),                             # Empty target
        ("hello", []),                                        # Empty word list
        ("race", ["care", "acre", "race", "rare"]),           # Multiple anagrams
        ("python", ["typhon", "nothpy", "java"]),             # Partial matches
        ("a", ["a", "b", "c", "a"])                           # Single character
    ]

    for target, word_list in test_cases:
        result = find_anagrams(target, word_list)
        print(f"Target: '{target}'")
        print(f"Word List: {word_list}")
        print(f"Anagrams: {result}")
        print("---")

def remove_even_numbers(numbers: list) -> list:
    """
    Remove even numbers from a given list.

    Parameters:
    numbers (list): A list of integers.

    Returns:
    list: A new list containing only the odd numbers from the input list.
    """
    # Use list comprehension to filter out even numbers
    # The condition `num % 2 != 0` ensures only odd numbers are included
    return [num for num in numbers if num % 2 != 0]

# Example usage and testing
if __name__ == "__main__":
    # Test cases to verify the function
    test_cases = [
        [1, 2, 3, 4, 5, 6],  # Mixed even and odd numbers
        [2, 4, 6, 8],        # All even numbers
        [1, 3, 5, 7],        # All odd numbers
        [],                  # Empty list
        [0],                 # Single even number
        [11]                 # Single odd number
    ]

    for test in test_cases:
        result = remove_even_numbers(test)
        print(f"Input: {test}")
        print(f"Result: {result}")
        print("---")


if __name__ == "__main__":
    pass
