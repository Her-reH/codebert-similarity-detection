def Diff(li1, li2):
    # Calculate the difference between the two lists
    diff1 = list(set(li1) - set(li2))
    diff2 = list(set(li2) - set(li1))
    # Combine the differences
    return diff1 + diff2
