def count_vowels(s):
    vowels = {'a', 'e', 'i', 'o', 'u'}
    count = 0

    # Check the first character
    if s[0] not in vowels and s[1] in vowels:
        count += 1

    # Check the middle characters
    for i in range(1, len(s) - 1):
        if s[i] not in vowels and (s[i - 1] in vowels or s[i + 1] in vowels):
            count += 1

    # Check the last character
    if s[-1] not in vowels and s[-2] in vowels:
        count += 1

    return count
