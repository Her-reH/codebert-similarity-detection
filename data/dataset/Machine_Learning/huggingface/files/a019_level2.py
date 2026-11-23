def count_consonants_near_vowels(input_str):
    total = 0
    vowels = ['a', 'e', 'i', 'o', 'u']
    for i in range(1, len(input_str) - 1):
        if input_str[i] not in vowels and (input_str[i - 1] in vowels or input_str[i + 1] in vowels):
            total += 1
    if input_str[0] not in vowels and input_str[1] in vowels:
        total += 1
    if input_str[-1] not in vowels and input_str[-2] in vowels:
        total += 1
    return total
