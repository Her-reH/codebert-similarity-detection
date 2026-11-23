def get_max_occuring_char(str1):
    ASCII_SIZE = 256
    ctr = [0] * ASCII_SIZE
    ch = ''
    max = -1

    # First loop: Count occurrences of each character
    for char in str1:
        ctr[ord(char)] += 1

    # Second loop: Find the character with the maximum count
    for char in str1:
        if ctr[ord(char)] > max:
            max = ctr[ord(char)]
            ch = char

    return ch
