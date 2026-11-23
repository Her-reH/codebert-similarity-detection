def binary_to_decimal(binary):
    # Store the original binary value for reference
    binary1 = binary
    # Initialize variables for decimal, index, and placeholder
    decimal, i, n = 0, 0, 0
    # Loop until the binary number is fully processed
    while(binary != 0):
        # Extract the last digit of the binary number
        dec = binary % 10
        # Calculate the decimal value using powers of 2
        decimal = decimal + dec * pow(2, i)
        # Remove the last digit from the binary number
        binary = binary // 10
        # Increment the index for the next power of 2
        i += 1
    # Return the final decimal value
    return (decimal)
