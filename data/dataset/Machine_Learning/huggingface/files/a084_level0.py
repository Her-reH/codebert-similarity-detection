def remove_words_with_length_k(input_string, k):
    """
    This function removes all words from the input_string that have a length of k.
    
    Parameters:
    input_string (str): The original string containing words.
    k (int): The length of words to be removed.
    
    Returns:
    str: A new string with words of length k removed.
    """
    
    # Check if the input_string is empty
    if not input_string:
        return input_string
    
    # Split the input string into a list of words
    words = input_string.split()
    
    # Use list comprehension to filter out words of length k
    filtered_words = [word for word in words if len(word) != k]
    
    # Join the filtered words back into a single string
    result = ' '.join(filtered_words)
    
    return result

def main():
    # Example usage of the remove_words_with_length_k function
    test_string = "The quick brown fox jumps over the lazy dog"
    k = 3
    print("Original String:", test_string)
    print("Modified String:", remove_words_with_length_k(test_string, k))

if __name__ == "__main__":
    main()
