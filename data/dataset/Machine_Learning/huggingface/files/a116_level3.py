def ntimes_list(nums, n):
    # Multiply each element in the list by n using a lambda function
    result = map(lambda x: n * x, nums)
    # Convert the map object to a list and return it
    return list(result)
