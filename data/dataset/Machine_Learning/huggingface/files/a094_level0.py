def remove_words(word_list: list, words_to_remove: list) -> list:
    """
    Remove specific words from a given list of words.

    Parameters:
    word_list (list): The original list of words.
    words_to_remove (list): The list of words to remove.

    Returns:
    list: A new list with the specified words removed.
    """
    # Use a list comprehension to filter out the words to remove
    # This is efficient and concise
    return [word for word in word_list if word not in words_to_remove]

# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        (["apple", "banana", "cherry", "date"], ["banana", "date"]),  # Normal case
        (["hello", "world", "hello"], ["hello"]),                     # Duplicates in input
        (["python", "java", "c++"], []),                              # No words to remove
        ([], ["example"]),                                            # Empty input list
        (["one", "two", "three"], ["four", "five"]),                  # Words to remove not in list
    ]

    for word_list, words_to_remove in test_cases:
        result = remove_words(word_list, words_to_remove)
        print(f"Original list: {word_list}")
        print(f"Words to remove: {words_to_remove}")
        print(f"Resulting list: {result}")
        print("---")
