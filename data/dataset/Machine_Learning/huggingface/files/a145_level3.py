def octal_To_Decimal(n):
    # Store the input octal number
    num = n;
    # Initialize decimal value to 0
    dec_value = 0;
    # Initialize base value to 1
    base = 1;
    # Temporary variable to process the number
    temp = num;
    # Loop until all digits are processed
    while (temp):
        # Extract the last digit of the octal number
        last_digit = temp % 10;
        # Remove the last digit from the number
        temp = int(temp / 10);
        # Update the decimal value with the current digit and base
        dec_value += last_digit * base;
        # Update the base for the next digit
        base = base * 8;
    # Return the final decimal value
    return dec_value;
