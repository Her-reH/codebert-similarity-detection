def count_common(words):
    """
    Count the most common words in a list and return the top four.
    :param words: List of words to analyze
    :return: List of tuples containing the top four most common words and their counts
    """
    word_freq = {}
    for word in words:
        if word in word_freq:
            word_freq[word] += 1
        else:
            word_freq[word] = 1
    
    sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
    return sorted_words[:4]
