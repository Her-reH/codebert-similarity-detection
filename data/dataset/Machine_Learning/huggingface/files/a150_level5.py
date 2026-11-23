def remove_duplicates(input_tuple):
    seen = set()
    output = tuple('MSP' if elem in seen or seen.add(elem) 
                   else elem for elem in input_tuple)
    return output
