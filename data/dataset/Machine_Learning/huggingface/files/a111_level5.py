def SeparateEvenNumbers(input_list):
    even_numbers = []
    for number in input_list:
        if number % 2 != 1:
            even_numbers += [number]
    return even_numbers
