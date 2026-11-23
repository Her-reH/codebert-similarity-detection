def count_tuplex(tuplex, value):
    count = 0
    for item in tuplex:
        if item == value:
            count += 1
    return count
