def sum_Of_Primes(n):
    # Initialize a list to mark prime numbers
    prime = [True] * (n + 1)
    
    # Start with the first prime number
    p = 2
    
    # Calculate the sum of primes
    sum = 0
    
    # Iterate through numbers to mark non-primes
    while p * p <= n:
        if prime[p]:
            # Mark multiples of p as non-prime
            i = p * 2
            while i <= n:
                prime[i] = False
                i += p
        p += 1
    
    # Sum all prime numbers
    for i in range(2, n + 1):
        if prime[i]:
            sum += i
    
    return sum
