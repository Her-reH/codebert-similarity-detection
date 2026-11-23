def is_permutation(s1, s2):
    if len(s1) != len(s2):
        return False
    
    sorted_s1 = sorted(s1)
    sorted_s2 = sorted(s2)
    
    i = 0
    while i < len(sorted_s1):
        if sorted_s1[i] != sorted_s2[i]:
            return False
        i += 1
    
    return True
