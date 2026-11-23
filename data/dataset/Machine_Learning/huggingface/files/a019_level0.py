def count_vowel_neighbors(s: str) -> int:
    """
    Counts the number of characters in the string that have vowels as their neighbors.

    Parameters:
    s (str): The input string to process.

    Returns:
    int: The count of characters with vowels as neighbors.
    """
    # Define the set of vowels for easy lookup
    vowels = {'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'}
    count = 0

    # Iterate through the string, checking neighbors for each character
    for i in range(len(s)):
        # Check if the current character is not a vowel
        if s[i] not in vowels:
            # Check the left neighbor (if exists)
            left_is_vowel = i > 0 and s[i - 1] in vowels
            # Check the right neighbor (if exists)
            right_is_vowel = i < len(s) - 1 and s[i + 1] in vowels
            # If either neighbor is a vowel, increment the count
            if left_is_vowel or right_is_vowel:
                count += 1

    return count


# Test cases to verify the solution
if __name__ == "__main__":
    test_cases = [
        "hello",       # 'h' (left neighbor 'e'), 'l' (right neighbor 'o')
        "world",       # 'w' (right neighbor 'o'), 'r' (left neighbor 'o')
        "aeiou",       # No characters with vowel neighbors (all are vowels)
        "xyz",         # No vowels in the string
        "a b c",       # 'b' has neighbors 'a' and 'c' (only 'a' is a vowel)
        "",            # Empty string
        "AaBbCc",      # 'B' (left neighbor 'A'), 'b' (right neighbor 'C')
    ]

    for test in test_cases:
        result = count_vowel_neighbors(test)
        print(f"Input: '{test}'")
        print(f"Count of characters with vowel neighbors: {result}")
        print("---")
