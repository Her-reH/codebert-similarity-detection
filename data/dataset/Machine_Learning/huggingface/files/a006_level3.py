def max_volume(s):
    # Initialize the maximum volume to zero
    maxvalue = 0
    # Iterate through possible values of i
    for i in range(s - 1):
        # Iterate through possible values of j
        for j in range(s):
            # Calculate k based on i and j
            k = s - i - j
            # Update the maximum volume if the current product is greater
            maxvalue = max(maxvalue, i * j * k)
    # Return the computed maximum volume
    return maxvalue
