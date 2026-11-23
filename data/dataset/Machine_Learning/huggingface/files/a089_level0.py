def reverse_vowels(s: str) -> str:
    """
    Reverse only the vowels in a given string.

    Parameters:
    s (str): The input string.

    Returns:
    str: The string with vowels reversed.
    """
    # Convert the string to a list for easier manipulation
    s_list = list(s)
    vowels = set('aeiouAEIOU')  # Set of vowels for quick lookup

    # Collect all vowels in the string
    vowel_indices = [i for i, char in enumerate(s_list) if char in vowels]

    # Reverse the vowels by swapping them in place
    left, right = 0, len(vowel_indices) - 1
    while left < right:
        # Swap vowels at left and right indices
        s_list[vowel_indices[left]], s_list[vowel_indices[right]] = (
            s_list[vowel_indices[right]], s_list[vowel_indices[left]]
        )
        left += 1
        right -= 1

    # Convert the list back to a string and return
    return ''.join(s_list)

# Example usage and testing
if __name__ == "__main__":
    test_cases = [
        "hello",        # Normal case
        "leetcode",     # Multiple vowels
        "aA",           # Mixed case vowels
        "xyz",          # No vowels
        "",             # Empty string
        "bcdfg",        # No vowels
        "AaEeIiOoUu"    # All vowels
    ]

    for test in test_cases:
        result = reverse_vowels(test)
        print(f"Input: {test}")
        print(f"Output: {result}")
        print("---")
