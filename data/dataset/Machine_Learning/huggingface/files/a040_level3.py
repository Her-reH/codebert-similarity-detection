def check_permutation(str1, str2):
    # Determine the lengths of the two input strings
    n1 = len(str1)
    n2 = len(str2)
    
    # If the lengths differ, they cannot be permutations
    if n1 != n2:
        return False
    
    # Sort both strings and convert them back to strings
    a = sorted(str1)
    str1 = " ".join(a)
    b = sorted(str2)
    str2 = " ".join(b)
    
    # Compare each character of the sorted strings
    for i in range(0, n1, 1):
        if str1[i] != str2[i]:
            return False
    
    # If all characters match, they are permutations
    return True
