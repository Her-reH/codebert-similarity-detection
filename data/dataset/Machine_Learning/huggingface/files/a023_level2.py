import math

def calculate_polite_number(value):
    value = value + 1
    return (int)(value + (math.log((value + math.log(value, 2)), 2)))
