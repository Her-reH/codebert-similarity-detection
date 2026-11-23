def split_even_odd(numbers):
    initial_even = next((num for num in numbers if num % 2 == 0), -1)
    initial_odd = next((num for num in numbers if num % 2 != 0), -1)
    return initial_even / initial_odd
