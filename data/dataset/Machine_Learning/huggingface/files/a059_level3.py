from collections import Counter

def count_common(words):
    # Use Counter to tally occurrences of each word in the list
    word_counts = Counter(words)
    # Retrieve the four most frequently occurring words
    top_four = word_counts.most_common(4)
    # Return the top four words and their counts
    return top_four
