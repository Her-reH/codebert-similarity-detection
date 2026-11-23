from collections import Counter
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import sys
from sklearn.neighbors import KNeighborsClassifier
from pathlib import Path


def roman_to_int(s: str) -> int:
    """
    Convert a Roman numeral to an integer.

    Parameters:
    s (str): A string representing a valid Roman numeral.

    Returns:
    int: The integer value of the Roman numeral.
    """
    # Mapping of Roman numerals to their integer values
    roman_to_int_map = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }

    total = 0  # Initialize the total value
    prev_value = 0  # Track the previous value to handle subtractive notation

    # Iterate through the Roman numeral string in reverse order
    for char in reversed(s):
        current_value = roman_to_int_map[char]

        # If the current value is less than the previous value, subtract it
        if current_value < prev_value:
            total -= current_value
        # Otherwise, add it to the total
        else:
            total += current_value

        # Update the previous value for the next iteration
        prev_value = current_value

    return total


# Test cases to verify the solution
if __name__ == "__main__":
    test_cases = [
        "III",       # 3
        "IV",        # 4
        "IX",        # 9
        "LVIII",     # 58
        "MCMXCIV",   # 1994
        "MMXXIII",   # 2023
        "XLII",      # 42
        "CDXLIV",    # 444
        "CMXCIX",    # 999
        "MMMCMXCIX"  # 3999
    ]

    for roman in test_cases:
        result = roman_to_int(roman)
        print(f"Roman: {roman} -> Integer: {result}")

def sum_of_odd_factors(n):
    """
    Calculate the sum of all odd factors of a given number n.

    Parameters:
    n (int): The number for which we want to find the odd factors.

    Returns:
    int: The sum of odd factors of n.
    """
    
    # Initialize the sum of odd factors
    sum_odd_factors = 0
    
    # Loop through all possible factors from 1 to sqrt(n)
    for i in range(1, int(n**0.5) + 1):
        # Check if i is a factor of n
        if n % i == 0:
            # Check if i is odd
            if i % 2 != 0:
                sum_odd_factors += i
            
            # Check the complementary factor n // i
            complementary_factor = n // i
            if complementary_factor != i and complementary_factor % 2 != 0:
                sum_odd_factors += complementary_factor
    
    return sum_odd_factors

def main():
    # Example input
    number = 36
    result = sum_of_odd_factors(number)
    print(f"The sum of odd factors of {number} is: {result}")

if __name__ == "__main__":
    main()

def remove_duplicate_words(word_list: list) -> list:
    """
    Remove duplicate words from a given list of strings.

    Parameters:
    word_list (list): A list of strings (words).

    Returns:
    list: A new list with duplicate words removed, preserving the original order.
    """
    # Handle edge case: if the input list is empty, return an empty list
    if not word_list:
        return []

    # Use a set to track seen words and a list to preserve order
    seen = set()
    unique_words = []

    for word in word_list:
        if word not in seen:
            unique_words.append(word)  # Add word to the result list
            seen.add(word)             # Mark the word as seen

    return unique_words

# Example usage
if __name__ == "__main__":
    test_cases = [
        ["apple", "banana", "apple", "orange", "banana"],  # Normal case with duplicates
        ["hello", "world", "hello", "hello"],              # Multiple duplicates
        [],                                                # Empty list
        ["single"],                                        # Single word
        ["one", "one", "one", "one"],                      # All duplicates
        ["a", "b", "c", "a", "b", "c"]                     # Mixed duplicates
    ]

    for test in test_cases:
        result = remove_duplicate_words(test)
        print(f"Input: {test}")
        print(f"Unique words: {result}")
        print("---")


if __name__ == "__main__":
    pass
