def pair_wise(l1):
    temp = []
    for i in range(len(l1) - 1):
        x = (l1[i], l1[i + 1])
        temp.append(x)
    return temp
