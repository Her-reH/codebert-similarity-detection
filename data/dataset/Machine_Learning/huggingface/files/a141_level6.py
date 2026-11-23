import re

def find_word_with_z(input_text):
    """
    Check if the input text contains a word with the letter 'z'.
    :param input_text: The text to search
    :return: A message indicating whether a match was found
    """
    # Use a list comprehension to check for words containing 'z'
    words_with_z = [word for word in input_text.split() if 'z' in word]
    
    # Return the appropriate message based on the result
    return 'Found a match!' if words_with_z else 'Not matched!'
