def filter_by_length(input_str, length):
    words = input_str.split()
    filtered_words = [word for word in words if len(word) != length]
    filtered_str = ' '.join(filtered_words)
    return filtered_str
