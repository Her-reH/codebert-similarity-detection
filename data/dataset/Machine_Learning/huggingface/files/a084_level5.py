def filter_by_length(text, length):
    words = text.split()
    filtered_words = []
    for word in words:
        if len(word) != length:
            filtered_words.append(word)
    return ' '.join(filtered_words)
