def verify_permutation(string1, string2):
    length1 = len(string1)
    length2 = len(string2)
    if length1 != length2:
        return False
    sorted_str1 = sorted(string1)
    string1 = " ".join(sorted_str1)
    sorted_str2 = sorted(string2)
    string2 = " ".join(sorted_str2)
    for index in range(0, length1, 1):
        if string1[index] != string2[index]:
            return False
    return True
