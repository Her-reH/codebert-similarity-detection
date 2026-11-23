def previous_palindrome(num):
    # Iterate from the number just below the input down to 1
    for x in range(num-1, 0, -1):
        # Check if the current number is a palindrome
        if str(x) == str(x)[::-1]:
            # Return the first palindrome found
            return x
