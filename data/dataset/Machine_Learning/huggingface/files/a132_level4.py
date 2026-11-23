def catalan_number(num):
    # Base case for Catalan numbers
    if num <= 1:
        return 1
    
    # Initialize the result variable
    res_num = 0
    
    # Iterate through the range to calculate the Catalan number
    for i in range(num):
        # Recursively calculate the product of Catalan numbers
        product = catalan_number(i) * catalan_number(num - i - 1)
        # Accumulate the result
        res_num += product
    
    # Return the final result
    return res_num
