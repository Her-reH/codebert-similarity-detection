def count_occurrences(string):
    count = 0
    for index in range(len(string)):
        if (string[index] == 's' and string[index + 1] == 't' and string[index + 2] == 'd'):
            count += 1
    return count
