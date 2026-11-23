def count_occurrences(s):
    # This function counts how many times 'std' appears in the string
    count = 0
    for i in range(len(s) - 2):  # Loop through the string, avoiding index error
        if (s[i] == 's' and s[i + 1] == 't' and s[i + 2] == 'd'):
            count += 1  # Increment count when 'std' is found
    return count
