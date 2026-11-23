from collections import Counter
import re

def top_frequent_words(input_text, count):
    tokens = re.findall('\w+', input_text)
    frequent_words = Counter(tokens).most_common(count)
    return list(frequent_words)
