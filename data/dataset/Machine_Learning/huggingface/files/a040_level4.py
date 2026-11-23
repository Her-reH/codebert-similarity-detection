def check_permutation(str1, str2):
    # Check lengths first
    if len(str1) != len(str2):
        return False
    
    # Sort and compare the strings
    sorted_str1 = sorted(str1)
    sorted_str2 = sorted(str2)
    
    # Join the sorted characters into strings
    str1_sorted = "".join(sorted_str1)
    str2_sorted = "".join(sorted_str2)
    
    # Compare the sorted strings
    for i in range(len(str1_sorted)):
        if str1_sorted[i] != str2_sorted[i]:
            return False
    
    return True
