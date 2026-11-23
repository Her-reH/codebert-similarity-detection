def count_With_Odd_SetBits(n):
    # Check if the number is odd
    if (n % 2 != 0):
        # Return half of the next even number
        return (n + 1) / 2
    # Count the number of set bits in the binary representation of n
    count = bin(n).count('1')
    # Initialize the answer as half of n
    ans = n / 2
    # If the count of set bits is odd, increment the answer by 1
    if (count % 2 != 0):
        ans += 1
    # Return the final result
    return ans
