from collections import defaultdict

def n_common_words(text, n):
    word_count = defaultdict(int)
    for word in text.split():
        word = ''.join(filter(str.isalpha, word.lower()))
        if word:
            word_count[word] += 1
    sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)
    return sorted_words[:n]
