import re
from collections import Counter

def n_common_words(text, n):
    word_list = re.findall('\w+', text)
    word_count = Counter(word_list)
    top_words = word_count.most_common(n)
    return list(top_words)
