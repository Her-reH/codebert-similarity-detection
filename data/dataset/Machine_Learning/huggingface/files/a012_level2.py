def calculate_prime_sum(limit):
    is_prime = [True] * (limit + 1)  
    current_prime = 2
    while current_prime * current_prime <= limit: 
        if is_prime[current_prime] == True:  
            multiple = current_prime * 2
            while multiple <= limit: 
                is_prime[multiple] = False
                multiple += current_prime 
        current_prime += 1    
    total_sum = 0
    for number in range(2, limit + 1): 
        if(is_prime[number]): 
            total_sum += number 
    return total_sum
