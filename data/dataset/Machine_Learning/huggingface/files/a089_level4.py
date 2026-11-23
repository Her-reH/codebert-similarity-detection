def reverse_vowels(str1):
    result_string = ""
    vowels = ""
    
    # First, collect all vowels in the string
    for char in str1:
        if char in "aeiouAEIOU":
            vowels += char
    
    # Then, build the result string by reversing vowels
    for char in str1:
        if char in "aeiouAEIOU":
            result_string += vowels[-1]
            vowels = vowels[:-1]
        else:
            result_string += char
    
    return result_string
