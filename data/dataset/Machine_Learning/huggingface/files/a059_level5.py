from collections import defaultdict

def count_common(words):
    word_counts = defaultdict(int)
    for word in words:
        word_counts[word] += 1
    sorted_counts = sorted(word_counts.items(), key=lambda x: x[1], reverse=True)
    return sorted_counts[:4]
