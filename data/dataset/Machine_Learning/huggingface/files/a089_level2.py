def flip_vowels(input_str):
    vowel_chars = ""
    for letter in input_str:
        if letter in "aeiouAEIOU":
            vowel_chars += letter
    final_str = ""
    for letter in input_str:
        if letter in "aeiouAEIOU":
            final_str += vowel_chars[-1]
            vowel_chars = vowel_chars[:-1]
        else:
            final_str += letter
    return final_str
