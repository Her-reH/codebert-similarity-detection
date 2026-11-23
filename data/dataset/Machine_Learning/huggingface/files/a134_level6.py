import re

def extract_words(text):
    """
    Extract words with 3 to 5 characters from the given text.
    :param text: The input string to search for words
    :return: A list of words with 3 to 5 characters
    """
    words = text.split()
    result = [word for word in words if 3 <= len(word) <= 5]
    return result
