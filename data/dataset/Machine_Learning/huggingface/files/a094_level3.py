def remove_words(list1, removewords):
    # Iterate through a copy of the input list
    for word in list(list1):
        # Check if the word is in the list of words to remove
        if word in removewords:
            # Remove the word from the original list
            list1.remove(word)
    # Return the modified list
    return list1
