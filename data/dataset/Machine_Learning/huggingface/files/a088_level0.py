def sum_of_proper_divisors(n):
    """Returns the sum of proper divisors of n."""
    if n < 2:
        return 0
    total = 1  # Start with 1 because it's a proper divisor for any n > 1
    # Loop through potential divisors from 2 to the square root of n
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:  # If i is a divisor
            total += i
            if i != n // i:  # Avoid adding the square root twice
                total += n // i
    return total

def sum_of_amicable_numbers(limit):
    """Returns the sum of all amicable numbers up to the specified limit."""
    amicable_numbers = set()  # Use a set to avoid duplicates
    for num in range(1, limit + 1):
        partner = sum_of_proper_divisors(num)
        if partner != num and partner <= limit:
            # Check if partner's proper divisors sum to num
            if sum_of_proper_divisors(partner) == num:
                amicable_numbers.add(num)
                amicable_numbers.add(partner)

    return sum(amicable_numbers)

def main():
    # Set the limit for the range of numbers to check for amicable pairs
    limit = 10000  # You can change this limit as needed
    result = sum_of_amicable_numbers(limit)
    print(f"The sum of all amicable numbers from 1 to {limit} is: {result}")

if __name__ == "__main__":
    main()
