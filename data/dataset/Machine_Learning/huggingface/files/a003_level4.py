def filter_evennumbers(nums):
    # Create a lambda function to check for even numbers
    is_even = lambda x: x % 2 == 0
    # Filter the list using the lambda function
    even_nums = list(filter(is_even, nums))
    return even_nums
