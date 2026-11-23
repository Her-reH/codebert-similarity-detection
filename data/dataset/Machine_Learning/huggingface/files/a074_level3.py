def flatten_list(list1):
    # Initialize an empty list to store the flattened result
    result_list = []
    # If the input list is empty, return the empty result list
    if not list1: return result_list
    # Use a stack to process nested lists
    stack = [list(list1)]
    # Process elements until the stack is empty
    while stack:
        # Get the current list from the stack
        c_num = stack.pop()
        # Remove the last element from the current list
        next = c_num.pop()
        # If the current list is not empty, push it back to the stack
        if c_num: stack.append(c_num)
        # If the next element is a list, push it to the stack
        if isinstance(next, list):
            if next: stack.append(list(next))
        # Otherwise, add the element to the result list
        else: result_list.append(next)
    # Reverse the result list to maintain the original order
    result_list.reverse()
    # Return the flattened list
    return result_list
