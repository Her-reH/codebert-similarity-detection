def count_Fac(n):  
    m = n  # Store the original value of n
    count = 0  # Initialize the count of factors
    i = 2  # Start checking from the smallest prime number
    while((i * i) <= m):  # Loop until i squared is less than or equal to m
        total = 0  # Initialize the count of current prime factor
        while (n % i == 0):  # Check if i is a factor of n
            n /= i  # Divide n by i
            total += 1  # Increment the count of the current prime factor
        temp = 0  # Temporary variable for counting
        j = 1  # Initialize j for the inner loop
        while((temp + j) <= total):  # Loop to count the number of factors
            temp += j  # Update temp
            count += 1  # Increment the total count of factors
            j += 1  # Increment j
        i += 1  # Move to the next potential factor
    if (n != 1):  # If n is still greater than 1, it's a prime factor
        count += 1  # Increment the count
    return count  # Return the total count of factors
