def count_std_in_string(input_string):
    total = 0
    length = len(input_string)
    index = 0
    while index < length - 2:
        if input_string[index:index + 3] == 'std':
            total += 1
        index += 1
    return total
