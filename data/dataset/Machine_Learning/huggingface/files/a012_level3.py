def sum_Of_Primes(n): 
    # Create a list to track prime numbers up to n
    prime = [True] * (n + 1)  
    p = 2
    # Sieve of Eratosthenes algorithm to mark non-prime numbers
    while p * p <= n: 
        if prime[p] == True:  
            # Mark multiples of p as non-prime
            i = p * 2
            while i <= n: 
                prime[i] = False
                i += p 
        p += 1    
    # Initialize sum to store the total of prime numbers
    sum = 0
    # Iterate through the list and add prime numbers to the sum
    for i in range (2, n + 1): 
        if(prime[i]): 
            sum += i 
    # Return the calculated sum of primes
    return sum
