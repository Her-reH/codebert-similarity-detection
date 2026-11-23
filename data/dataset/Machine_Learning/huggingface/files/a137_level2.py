def find_previous_palindrome(number):
    for y in range(number - 1, 0, -1):
        if str(y) == str(y)[::-1]:
            return y
