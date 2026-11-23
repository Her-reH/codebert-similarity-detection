from collections import Counter

def count_common(words):
    top_four = Counter(words).most_common(4)
    return top_four
