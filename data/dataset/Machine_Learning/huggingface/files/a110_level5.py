import re
from collections import defaultdict

def top_n_words(text, n):
    word_list = re.findall(r'\w+', text.lower())
    word_count = defaultdict(int)
    
    for word in word_list:
        word_count[word] += 1
    
    sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)
    return sorted_words[:n]
