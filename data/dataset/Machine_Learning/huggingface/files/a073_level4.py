def count_Primes_nums(n):
    ctr = 0
    for num in range(n):
        if num > 1:
            is_prime = True
            for i in range(2, num):
                if (num % i) == 0:
                    is_prime = False
                    break
            if is_prime:
                ctr += 1
    return ctr
