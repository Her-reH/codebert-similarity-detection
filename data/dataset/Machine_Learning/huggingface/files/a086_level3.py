def count_Hexadecimal(L, R):
    # Initialize a counter to keep track of hexadecimal digits
    count = 0;  
    
    # Iterate through the range from L to R (inclusive)
    for i in range(L, R + 1): 
        # Check if the number is between 10 and 15 (single-digit hexadecimal)
        if (i >= 10 and i <= 15): 
            count += 1;  
        # For numbers greater than 15, check each digit in hexadecimal
        elif (i > 15): 
            k = i;  
            # Process each digit of the number in base 16
            while (k != 0):  
                # If the digit is a hexadecimal letter (10-15), increment the count
                if (k % 16 >= 10): 
                    count += 1;  
                # Move to the next digit
                k = k // 16;  
    
    # Return the total count of hexadecimal digits
    return count;
