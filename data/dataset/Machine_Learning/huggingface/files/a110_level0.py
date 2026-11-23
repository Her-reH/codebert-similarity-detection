from collections import Counter
import re

def find_n_most_common_words(text: str, n: int) -> list[tuple[str, int]]:
    """
    Find the n most common words in a given text and their occurrences.

    Parameters:
    text (str): The input text to analyze.
    n (int): The number of most common words to return.

    Returns:
    list[tuple[str, int]]: A list of tuples containing the word and its count, sorted by frequency.
    """
    # Handle edge cases: empty text or invalid n
    if not text or n <= 0:
        return []

    # Normalize the text: convert to lowercase and remove non-alphabetic characters
    text = re.sub(r'[^a-zA-Z\s]', '', text.lower())

    # Split the text into words
    words = text.split()

    # Count the occurrences of each word using Counter
    word_counts = Counter(words)

    # Get the n most common words
    most_common_words = word_counts.most_common(n)

    return most_common_words

# Example usage
if __name__ == "__main__":
    test_text = "Hello world! Hello everyone. This is a test. Hello world!"
    n = 2
    result = find_n_most_common_words(test_text, n)
    print(f"The {n} most common words and their occurrences are: {result}")
