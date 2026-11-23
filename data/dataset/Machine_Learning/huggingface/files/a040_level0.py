def are_permutations(str1: str, str2: str) -> bool:
    """
    Check if two strings are permutations of each other.

    Parameters:
    str1 (str): The first string.
    str2 (str): The second string.

    Returns:
    bool: True if the strings are permutations of each other, False otherwise.
    """
    # Edge case: If the lengths are different, they cannot be permutations
    if len(str1) != len(str2):
        return False

    # Use a dictionary to count the frequency of each character in str1
    char_count = {}
    for char in str1:
        char_count[char] = char_count.get(char, 0) + 1

    # Decrement the count for each character in str2
    for char in str2:
        if char not in char_count:
            return False  # Character not in str1
        char_count[char] -= 1
        if char_count[char] < 0:
            return False  # More occurrences in str2 than in str1

    # If all counts are zero, the strings are permutations
    return all(count == 0 for count in char_count.values())

# Example usage
if __name__ == "__main__":
    test_cases = [
        ("listen", "silent"),  # True
        ("hello", "world"),    # False
        ("abc", "cba"),        # True
        ("aabb", "abab"),      # True
        ("a", "a"),            # True
        ("", ""),              # True
        ("abc", "abcd"),       # False (different lengths)
        ("abc", "def"),        # False (no common characters)
    ]

    for str1, str2 in test_cases:
        result = are_permutations(str1, str2)
        print(f"Are '{str1}' and '{str2}' permutations? {result}")
