def filter_long_words(length, text):
    long_words_list = []
    words = text.split(" ")
    for word in words:
        if len(word) > length:
            long_words_list.append(word)
    return long_words_list
