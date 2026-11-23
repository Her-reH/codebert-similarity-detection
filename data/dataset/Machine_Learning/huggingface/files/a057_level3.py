from collections import defaultdict

def get_unique(test_list):
    # Create a defaultdict to store lists of values grouped by the second element of each sublist
    res = defaultdict(list)
    # Iterate through each sublist in the input list
    for sub in test_list:
        # Append the first element of the sublist to the list corresponding to the second element
        res[sub[1]].append(sub[0])
    # Convert the defaultdict to a regular dictionary
    res = dict(res)
    # Initialize a new dictionary to store the count of unique values for each key
    res_dict = dict()
    # Iterate through each key in the result dictionary
    for key in res:
        # Calculate the number of unique values for the current key and store it in the new dictionary
        res_dict[key] = len(list(set(res[key])))
    # Return the result dictionary as a string
    return str(res_dict)
