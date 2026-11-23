def find_remainder(arr, lens, n):
    # Initialize the multiplication result to 1
    mul = 1
    # Iterate through the array elements
    for i in range(lens):
        # Calculate the product of remainders
        mul = (mul * (arr[i] % n)) % n
    # Return the final remainder
    return mul % n
