def long_words(n, str):
    # Initialize an empty list to store words longer than n
    word_len = []
    # Split the input string into individual words
    txt = str.split(" ")
    # Iterate through each word in the list
    for x in txt:
        # Check if the word's length is greater than n
        if len(x) > n:
            # Add the word to the list if it meets the condition
            word_len.append(x)
    # Return the list of words longer than n
    return word_len
