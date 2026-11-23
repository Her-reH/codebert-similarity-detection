def long_words(n, str):
    txt = str.split(" ")
    word_len = []
    for x in txt:
        if len(x) > n:
            word_len.append(x)
    return word_len
