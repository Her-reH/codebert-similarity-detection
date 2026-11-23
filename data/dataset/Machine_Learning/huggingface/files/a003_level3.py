def filter_evennumbers(nums):
    # Extract even numbers from the list using a lambda function
    even_nums = list(filter(lambda x: x % 2 == 0, nums))
    # Return the list of even numbers
    return even_nums
