def find_long_words(n, text):
    long_words_list = []
    words = text.split(" ")
    i = 0
    while i < len(words):
        if len(words[i]) > n:
            long_words_list.append(words[i])
        i += 1
    return long_words_list
