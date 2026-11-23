def find_most_frequent_char(input_str):
    MAX_ASCII = 256
    count = [0] * MAX_ASCII
    highest = -1
    frequent_char = ''
    for char in input_str:
        count[ord(char)] += 1
    for char in input_str:
        if highest < count[ord(char)]:
            highest = count[ord(char)]
            frequent_char = char
    return frequent_char
