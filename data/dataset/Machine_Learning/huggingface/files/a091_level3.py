def ngcd(x, y):
    # Initialize the counter for finding the greatest common divisor
    i = 1
    # Loop through numbers up to the smaller of x and y
    while (i <= x and i <= y):
        # Check if i divides both x and y
        if (x % i == 0 and y % i == 0):
            gcd = i  # Update the gcd if i is a common divisor
        i += 1
    return gcd  # Return the greatest common divisor

def num_comm_div(x, y):
    # Compute the greatest common divisor of x and y
    n = ngcd(x, y)
    # Initialize the result counter for common divisors
    result = 0
    # Calculate the square root of n for optimization
    z = int(n**0.5)
    # Loop through numbers up to the square root of n
    i = 1
    while (i <= z):
        # Check if i divides n
        if (n % i == 0):
            result += 2  # Increment result by 2 for both i and n/i
            # If i equals n/i, decrement result by 1 to avoid double-counting
            if (i == n / i):
                result -= 1
        i += 1
    return result  # Return the total number of common divisors
