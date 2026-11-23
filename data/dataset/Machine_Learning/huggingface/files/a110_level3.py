from collections import Counter
import re

def n_common_words(text, n):
    # Extract all words from the input text using a regular expression
    words = re.findall('\w+', text)
    # Find the 'n' most common words and their frequencies
    n_common_words = Counter(words).most_common(n)
    # Return the list of most common words and their counts
    return list(n_common_words)
