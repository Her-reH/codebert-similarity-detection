def count_streaks(s):
    occurrences = 0
    index = 0
    while index < len(s) - 2:
        if s[index] == 's' and s[index + 1] == 't' and s[index + 2] == 'd':
            occurrences += 1
        index += 1
    return occurrences
