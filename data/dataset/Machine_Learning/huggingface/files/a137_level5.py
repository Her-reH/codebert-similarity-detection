def find_previous_palindrome(number):
    x = number - 1
    while x > 0:
        if str(x) == str(x)[::-1]:
            return x
        x -= 1
