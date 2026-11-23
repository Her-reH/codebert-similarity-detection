def catalan_number(num):
    # Base case: Catalan number for 0 or 1 is 1
    if num <= 1:
        return 1
    # Initialize the result variable
    res_num = 0
    # Calculate the Catalan number using recursion
    for i in range(num):
        res_num += catalan_number(i) * catalan_number(num - i - 1)
    # Return the computed Catalan number
    return res_num
