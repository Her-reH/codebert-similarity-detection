def pair_wise(l1):
    temp = []
    i = 0
    while i < len(l1) - 1:
        temp.append((l1[i], l1[i + 1]))
        i += 1
    return temp
