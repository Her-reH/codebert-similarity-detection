def check_Consecutive(l):
    # Verify if the list contains consecutive integers
    # by comparing the sorted list to a range from min to max
    return sorted(l) == list(range(min(l), max(l) + 1))
