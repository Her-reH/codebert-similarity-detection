def count_occurrences_in_list(items, target):
    counter = 0
    for idx in range(len(items)):
        if target in items[idx]:
            counter += 1
    return counter
