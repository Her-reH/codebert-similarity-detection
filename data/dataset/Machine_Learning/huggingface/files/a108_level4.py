def nth_nums(nums, n):
    # Create a list to store the results
    results = []
    
    # Iterate through each number in the input list
    for num in nums:
        # Calculate the nth power of the current number
        powered_num = num ** n
        # Append the result to the list
        results.append(powered_num)
    
    # Return the final list of nth powers
    return results
