def Split(input_list): 
    even_list = [] 
    numbers = input_list.copy()  # Create a copy of the input list for iteration
    for number in numbers: 
        if (number % 2 == 0): 
            even_list.append(number)  
    return even_list
