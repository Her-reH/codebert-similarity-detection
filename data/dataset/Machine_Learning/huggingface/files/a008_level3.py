def maximum_Sum(list1):
    # Initialize maxi with a very small value
    maxi = -100000
    # Iterate through each sublist in the list
    for x in list1:
        # Initialize sum for the current sublist
        sum = 0
        # Calculate the sum of elements in the sublist
        for y in x:
            sum += y
        # Update maxi with the maximum sum found so far
        maxi = max(sum, maxi)
    # Return the maximum sum
    return maxi
