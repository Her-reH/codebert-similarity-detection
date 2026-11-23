def sum_amicable_numbers(max_num):
    if not isinstance(max_num, int):
        return "Input must be an integer!"
    if max_num <= 0:
        return "Input must be greater than 0!"
    
    amicable_pairs = set()
    for i in range(2, max_num + 1):
        if i in amicable_pairs:
            continue
        sum_divisors = sum([x for x in range(1, i) if i % x == 0])
        sum_divisors2 = sum([x for x in range(1, sum_divisors) if sum_divisors % x == 0])
        if i == sum_divisors2 and i != sum_divisors:
            amicable_pairs.add(i)
            amicable_pairs.add(sum_divisors)
    
    return sum(amicable_pairs)
