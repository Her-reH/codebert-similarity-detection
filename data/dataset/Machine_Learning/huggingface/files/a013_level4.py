def calculate_digit_lengths(tup):
    return sum(len(str(element)) for element in tup)

def arrange_list(input_list):
    input_list.sort(key=calculate_digit_lengths)
    return str(input_list)
