def filter_words(word_list, exclude_words):
    """
    Filters out words from a list that are present in the exclude_words list.
    :param word_list: The list of words to filter
    :param exclude_words: The list of words to exclude
    :return: A new list with the excluded words removed
    """
    return [word for word in word_list if word not in exclude_words]
