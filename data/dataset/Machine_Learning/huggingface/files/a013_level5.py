def count_digits(tup):
    total = 0
    for element in tup:
        total += len(str(element))
    return total

def sort_list(test_list):
    sorted_list = sorted(test_list, key=count_digits)
    return str(sorted_list)
