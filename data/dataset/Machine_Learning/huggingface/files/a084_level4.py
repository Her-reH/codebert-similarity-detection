def remove_length(test_str, K):
    # Split the string into words
    words = test_str.split()
    
    # Filter out words of length K
    filtered_words = []
    for word in words:
        if len(word) != K:
            filtered_words.append(word)
    
    # Join the filtered words back into a string
    result = ' '.join(filtered_words)
    
    return result
