from collections import Counter

def find_frequent_terms(terms):
    term_frequencies = Counter(terms)
    top_entries = term_frequencies.most_common(4)
    return top_entries
