def reverse_vowels(input_str):
    vowels = [char for char in input_str if char in "aeiouAEIOU"]
    reversed_vowels = vowels[::-1]
    result = []
    vowel_index = 0
    
    for char in input_str:
        if char in "aeiouAEIOU":
            result.append(reversed_vowels[vowel_index])
            vowel_index += 1
        else:
            result.append(char)
    
    return ''.join(result)
