def find_most_frequent_char(input_string):
    """
    Find the character that occurs most frequently in the given string.
    :param input_string: The string to analyze
    :return: The most frequently occurring character
    """
    char_count = {}
    for char in input_string:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    
    max_count = 0
    most_frequent_char = ''
    for char, count in char_count.items():
        if count > max_count:
            max_count = count
            most_frequent_char = char
    
    return most_frequent_char
