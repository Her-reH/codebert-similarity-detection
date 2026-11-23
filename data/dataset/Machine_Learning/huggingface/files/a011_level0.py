def count_std_occurrences(input_string: str) -> int:
    """
    Count the number of times the substring 'std' appears in the input string.

    Parameters:
    input_string (str): The string to search within.

    Returns:
    int: The number of occurrences of 'std'.
    """
    # Edge case: If the string is empty or shorter than 'std', return 0
    if not input_string or len(input_string) < 3:
        return 0

    count = 0
    # Iterate through the string and check for 'std'
    for i in range(len(input_string) - 2):
        if input_string[i:i+3] == 'std':
            count += 1

    return count

# Example usage
if __name__ == "__main__":
    test_cases = [
        "std is a standard for programming.",  # Normal case
        "stdstdstd",                           # Multiple occurrences
        "no match here",                       # No occurrence
        "",                                    # Empty string
        "st",                                  # String too short
        "stdstdstdstd"                         # Overlapping occurrences
    ]

    for test in test_cases:
        result = count_std_occurrences(test)
        print(f"Input: '{test}'")
        print(f"Occurrences of 'std': {result}")
        print("---")
