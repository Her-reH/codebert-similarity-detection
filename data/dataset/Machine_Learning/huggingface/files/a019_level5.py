def count_vowels(test_str):
    vow_list = {'a', 'e', 'i', 'o', 'u'}
    res = 0
    length = len(test_str)
    
    # Check middle characters
    for i in range(1, length - 1):
        if test_str[i] not in vow_list:
            if test_str[i - 1] in vow_list or test_str[i + 1] in vow_list:
                res += 1
    
    # Check first character
    if length > 1 and test_str[0] not in vow_list and test_str[1] in vow_list:
        res += 1
    
    # Check last character
    if length > 1 and test_str[-1] not in vow_list and test_str[-2] in vow_list:
        res += 1
    
    return res
