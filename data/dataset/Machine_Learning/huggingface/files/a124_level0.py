def search_pattern(main_string: str, pattern: str) -> tuple[bool, int]:
    """
    Search for a literal string (pattern) in a main string and find its location.

    Parameters:
    main_string (str): The string in which to search.
    pattern (str): The substring to search for.

    Returns:
    tuple[bool, int]: A tuple containing:
        - A boolean indicating whether the pattern was found.
        - The starting index of the pattern in the main string (or -1 if not found).
    """
    # Check for invalid inputs
    if not isinstance(main_string, str) or not isinstance(pattern, str):
        raise ValueError("Both inputs must be strings.")

    # Use the find() method to get the starting index of the pattern
    index = main_string.find(pattern)

    # Return a tuple: (True/False, index)
    return (index != -1, index)

# Example usage
if __name__ == "__main__":
    test_cases = [
        ("Hello, world!", "world"),  # Pattern exists
        ("Python programming", "Java"),  # Pattern does not exist
        ("", "empty"),  # Empty main string
        ("Case sensitive", "case"),  # Case-sensitive search
        ("Repeated words words", "words")  # Multiple occurrences
    ]

    for main_str, pat in test_cases:
        found, location = search_pattern(main_str, pat)
        print(f"Main string: '{main_str}'")
        print(f"Pattern: '{pat}'")
        print(f"Found: {found}, Location: {location}")
        print("---")
