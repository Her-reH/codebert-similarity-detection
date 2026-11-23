def count_lowercase_chars(input_str):
    lowercase_count = 0
    for char in range(len(input_str)):
        if input_str[char] >= 'a' and input_str[char] <= 'z':
            lowercase_count += 1
    return lowercase_count
