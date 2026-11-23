def maximum_Sum(list1):
    maxi = -100000
    for x in list1:
        total = 0
        for y in x:
            total += y
        if total > maxi:
            maxi = total
    return maxi
