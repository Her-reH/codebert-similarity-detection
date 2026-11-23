from collections import Counter

def most_common_words(word_dict: dict, n: int = 1) -> list:
    """
    Find the most common words in a dictionary.

    Parameters:
    word_dict (dict): A dictionary where keys are words and values are their counts.
    n (int): The number of most common words to return. Default is 1.

    Returns:
    list: A list of tuples containing the most common words and their counts.
    """
    # Handle edge case: empty dictionary
    if not word_dict:
        return []

    # Use Counter to count word frequencies
    word_counter = Counter(word_dict)

    # Get the n most common words
    most_common = word_counter.most_common(n)

    return most_common

# Example usage
if __name__ == "__main__":
    # Test cases
    test_dict = {
        "apple": 5,
        "banana": 3,
        "cherry": 5,
        "date": 2,
        "elderberry": 1
    }

    # Test 1: Default (most common word)
    print("Most common word:", most_common_words(test_dict))

    # Test 2: Top 3 most common words
    print("Top 3 most common words:", most_common_words(test_dict, 3))

    # Test 3: Empty dictionary
    print("Empty dictionary:", most_common_words({}))

    # Test 4: Single word dictionary
    print("Single word dictionary:", most_common_words({"apple": 1}))

    # Test 5: All words with the same frequency
    print("All words with same frequency:", most_common_words({"apple": 2, "banana": 2}))
