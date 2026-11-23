def lower_ctr(str):
    # Initialize a counter for lowercase letters
    lower_ctr = 0
    # Iterate through each character in the string
    for i in range(len(str)):
        # Check if the character is a lowercase letter
        if str[i] >= 'a' and str[i] <= 'z':
            # Increment the counter if the condition is met
            lower_ctr += 1
    # Return the total count of lowercase letters
    return lower_ctr
