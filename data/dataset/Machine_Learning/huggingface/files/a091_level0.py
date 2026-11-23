def find_divisors(n):
    """
    Helper function to find all divisors of a number n.
    Returns a set of divisors to avoid duplicates and for efficient lookup.
    """
    divisors = set()
    # Iterate from 1 to the square root of n to find divisors
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:  # If i is a divisor
            divisors.add(i)  # Add the divisor
            divisors.add(n // i)  # Add the corresponding divisor
    return divisors

def common_divisors(num1, num2):
    """
    Function to find common divisors between two numbers.
    Returns a list of common divisors.
    """
    # Find divisors of both numbers
    divisors_num1 = find_divisors(num1)
    divisors_num2 = find_divisors(num2)

    # Find common divisors using set intersection
    common = divisors_num1.intersection(divisors_num2)

    # Return common divisors as a sorted list
    return sorted(common)

def main():
    # Example usage of the common_divisors function
    num1 = 24
    num2 = 36
    result = common_divisors(num1, num2)
    print(f"Common divisors of {num1} and {num2}: {result}")

if __name__ == "__main__":
    main()
