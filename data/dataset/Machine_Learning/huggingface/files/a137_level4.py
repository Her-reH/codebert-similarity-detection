def previous_palindrome(num):
    # Start searching from the number just below the given number
    current = num - 1
    # Iterate downwards until we find a palindrome
    while current > 0:
        # Check if the current number is a palindrome
        if str(current) == str(current)[::-1]:
            return current
        # Move to the next lower number
        current -= 1
