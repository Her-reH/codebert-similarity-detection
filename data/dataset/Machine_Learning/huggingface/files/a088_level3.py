def amicable_numbers_sum(limit):
    # Ensure the input is a valid integer
    if not isinstance(limit, int):
        return "Input is not an integer!"
    # Check if the input is a positive number
    if limit < 1:
        return "Input must be bigger than 0!"
    # Initialize a set to store amicable numbers
    amicables = set()
    # Iterate through numbers from 2 to the limit
    for num in range(2, limit+1):
        # Skip if the number is already in the set
        if num in amicables:
            continue
        # Calculate the sum of proper divisors of the current number
        sum_fact = sum([fact for fact in range(1, num) if num % fact == 0])
        # Calculate the sum of proper divisors of the sum_fact
        sum_fact2 = sum([fact for fact in range(1, sum_fact) if sum_fact % fact == 0])
        # Check if the numbers form an amicable pair
        if num == sum_fact2 and num != sum_fact:
            # Add both numbers to the set
            amicables.add(num)
            amicables.add(sum_fact2)
    # Return the sum of all amicable numbers found
    return sum(amicables)
