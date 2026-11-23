def find_most_frequent_char(input_str):
    ASCII_RANGE = 256
    count = [0] * ASCII_RANGE
    max_count = -1
    frequent_char = ''

    for char in input_str:
        count[ord(char)] += 1

    for char in input_str:
        if count[ord(char)] > max_count:
            max_count = count[ord(char)]
            frequent_char = char

    return frequent_char
