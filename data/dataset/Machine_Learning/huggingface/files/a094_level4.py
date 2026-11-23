def remove_words(list1, removewords):
    # Create a copy of the list to iterate over
    words_to_check = list(list1)
    
    # Iterate over the copied list
    for word in words_to_check:
        # Check if the word is in the removewords list
        if word in removewords:
            # Remove the word from the original list
            list1.remove(word)
    
    # Return the modified list
    return list1
