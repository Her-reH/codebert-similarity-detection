def count_lowercase_chars(s):
    count = 0
    for char in s:
        if 'a' <= char <= 'z':
            count += 1
    return count
