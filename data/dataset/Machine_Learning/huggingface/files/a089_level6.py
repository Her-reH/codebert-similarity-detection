def reverse_vowels(input_str):
    """
    Reverse the vowels in the given string.
    :param input_str: The string to process
    :return: The string with vowels reversed
    """
    # Extract vowels from the string
    vowel_list = [char for char in input_str if char.lower() in "aeiou"]
    
    # Reverse the list of vowels
    vowel_list.reverse()
    
    # Reconstruct the string with reversed vowels
    result = []
    vowel_index = 0
    for char in input_str:
        if char.lower() in "aeiou":
            result.append(vowel_list[vowel_index])
            vowel_index += 1
        else:
            result.append(char)
    
    return ''.join(result)
