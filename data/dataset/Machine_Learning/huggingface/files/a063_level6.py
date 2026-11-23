def filter_long_words(length, text):
    """
    Filters words longer than a specified length from a given text.
    :param length: The minimum length of words to filter
    :param text: The input text to process
    :return: A list of words longer than the specified length
    """
    return [word for word in text.split() if len(word) > length]
