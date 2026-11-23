def generate_adjacent(elem, sequence = []): 
    if not elem: 
        yield sequence 
    else: 
        yield from [item for k in range(elem[0] - 1, elem[0] + 2) 
                   for item in generate_adjacent(elem[1:], sequence + [k])] 

def fetch_coordinates(input_tuple):
    result = list(generate_adjacent(input_tuple))
    return (result)
