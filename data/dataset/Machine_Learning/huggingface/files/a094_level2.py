def filter_words(word_list, exclude_words):
    for term in list(word_list):
        if term in exclude_words:
            word_list.remove(term)
    return word_list
