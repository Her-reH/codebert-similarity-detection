def contains_z(word: str) -> bool:
    """
    Check if a word contains the letter 'z' (case-insensitive).

    Parameters:
    word (str): The word to check.

    Returns:
    bool: True if the word contains 'z', False otherwise.
    """
    # Handle edge case: empty string
    if not word:
        return False

    # Convert the word to lowercase for case-insensitive comparison
    lowercase_word = word.lower()

    # Check if 'z' is in the word
    return 'z' in lowercase_word

# Test cases
if __name__ == "__main__":
    test_cases = [
        "zebra",       # Contains 'z'
        "amazing",     # Contains 'z'
        "apple",       # Does not contain 'z'
        "",            # Empty string
        "Zoo",         # Contains 'Z' (uppercase)
        "123zabc",     # Contains 'z' in a mixed string
        "Python",      # Does not contain 'z'
    ]

    for test in test_cases:
        result = contains_z(test)
        print(f"Word: '{test}' -> Contains 'z': {result}")
