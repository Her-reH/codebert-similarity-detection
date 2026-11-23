def lower_ctr(str):
    # Initialize the counter
    lower_ctr = 0
    
    # Iterate through the string
    for i in range(len(str)):
        # Check if the character is lowercase
        if 'a' <= str[i] <= 'z':
            # Increment the counter
            lower_ctr += 1
    
    # Return the final count
    return lower_ctr
