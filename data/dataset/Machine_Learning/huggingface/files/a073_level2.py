def calculate_prime_count(limit):
    prime_counter = 0
    for number in range(limit):
        if number <= 1:
            continue
        for divisor in range(2, number):
            if (number % divisor) == 0:
                break
        else:
            prime_counter += 1
    return prime_counter
