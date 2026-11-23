def shortlist_long_words(words: list, n: int) -> list:
    """
    Shortlist words from a given list that are longer than a specified length.

    Parameters:
    words (list): A list of words (strings).
    n (int): The minimum length threshold for words to be included in the shortlist.

    Returns:
    list: A list of words that are longer than n characters.
    """
    # Edge case: If the input list is empty, return an empty list
    if not words:
        return []

    # Use list comprehension to filter words longer than n
    # This is efficient and concise, following Python best practices
    return [word for word in words if len(word) > n]

# Example usage
if __name__ == "__main__":
    # Test cases to verify the function
    test_words = ["apple", "banana", "kiwi", "mango", "grapefruit"]
    test_n = 5

    # Call the function and print the result
    result = shortlist_long_words(test_words, test_n)
    print(f"Words longer than {test_n} characters: {result}")

    # Additional test cases for edge cases
    print(shortlist_long_words([], 3))  # Empty list
    print(shortlist_long_words(["a", "bb", "ccc"], 2))  # Some words shorter than n
    print(shortlist_long_words(["hello", "world"], 10))  # No words longer than n
