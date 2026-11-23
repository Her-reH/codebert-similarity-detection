def filter_by_length(text, length):
    """
    Filters out words of a specific length from the given text.
    :param text: The input string
    :param length: The length of words to remove
    :return: The filtered string
    """
    words = text.split()
    filtered_words = []
    for word in words:
        if len(word) != length:
            filtered_words.append(word)
    return ' '.join(filtered_words)
