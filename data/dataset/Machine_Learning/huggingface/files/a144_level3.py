def div_even_odd(list1):
    # Find the first even number in the list, or return -1 if none exists
    first_even = next((el for el in list1 if el % 2 == 0), -1)
    # Find the first odd number in the list, or return -1 if none exists
    first_odd = next((el for el in list1 if el % 2 != 0), -1)
    # Return the division of the first even by the first odd number
    return (first_even / first_odd)
