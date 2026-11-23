def remove_odd(l):
    # Iterate through the list in reverse to avoid skipping elements
    for i in range(len(l) - 1, -1, -1):
        if l[i] % 2 != 0:
            l.pop(i)
    return l
