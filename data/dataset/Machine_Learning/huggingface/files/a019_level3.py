def count_vowels(test_str):
    # Initialize the result counter to zero
    res = 0
    # Define the list of vowels
    vow_list = ['a', 'e', 'i', 'o', 'u']
    # Iterate through the string, excluding the first and last characters
    for idx in range(1, len(test_str) - 1):
        # Check if the current character is not a vowel but is surrounded by vowels
        if test_str[idx] not in vow_list and (test_str[idx - 1] in vow_list or test_str[idx + 1] in vow_list):
            # Increment the result counter
            res += 1
    # Check the first character of the string
    if test_str[0] not in vow_list and test_str[1] in vow_list:
        # Increment the result counter
        res += 1
    # Check the last character of the string
    if test_str[-1] not in vow_list and test_str[-2] in vow_list:
        # Increment the result counter
        res += 1
    # Return the final count
    return res
