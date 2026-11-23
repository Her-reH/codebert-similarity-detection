def extract_singly(test_list):
    # Initialize an empty list to store the result
    res = []
    # Use a set to track unique elements
    temp = set()
    # Iterate through each inner list in the test_list
    for inner in test_list:
        # Iterate through each element in the inner list
        for ele in inner:
            # Check if the element is not already in the set
            if not ele in temp:
                # Add the element to the set and result list
                temp.add(ele)
                res.append(ele)
    # Return the list of unique elements
    return (res)
