def reverse_vowels(str1):
    # Collect all vowels from the input string
    vowels = ""
    for char in str1:
        if char in "aeiouAEIOU":
            vowels += char
    
    # Build the result string with vowels reversed
    result_string = ""
    for char in str1:
        if char in "aeiouAEIOU":
            # Append the last vowel from the collected vowels
            result_string += vowels[-1]
            # Remove the last vowel from the collected vowels
            vowels = vowels[:-1]
        else:
            # Append non-vowel characters as they are
            result_string += char
    
    # Return the final string with reversed vowels
    return result_string
