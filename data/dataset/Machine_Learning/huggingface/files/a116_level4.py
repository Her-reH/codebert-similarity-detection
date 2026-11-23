def ntimes_list(nums, n):
    # Create a new list to store the results
    multiplied_list = []
    
    # Iterate through each number in the input list
    for num in nums:
        # Multiply the number by n and append to the new list
        multiplied_list.append(num * n)
    
    # Return the final list
    return multiplied_list
