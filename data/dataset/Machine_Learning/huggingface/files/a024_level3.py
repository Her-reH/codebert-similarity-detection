def adjac(ele, sub = []):
    # If the input list is empty, yield the current sublist
    if not ele:
        yield sub
    else:
        # Generate all possible adjacent coordinates recursively
        yield from [idx for j in range(ele[0] - 1, ele[0] + 2)
                   for idx in adjac(ele[1:], sub + [j])]

def get_coordinates(test_tup):
    # Compute all adjacent coordinates for the input tuple
    res = list(adjac(test_tup))
    # Return the list of coordinates
    return (res)
