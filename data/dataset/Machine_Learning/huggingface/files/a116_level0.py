def print_n_times(input_list, n):
    """
    Print each element of the input_list n times using the map function.

    Parameters:
    input_list (list): The list of elements to be printed.
    n (int): The number of times each element should be printed.
    """
    # Create a function to repeat an element n times
    def repeat_element(element):
        return [element] * n  # Returns a list containing the element n times

    # Use the map function to apply repeat_element to each item in input_list
    repeated_list = map(repeat_element, input_list)
    
    # Flatten the repeated_list and print each element
    for sublist in repeated_list:
        for item in sublist:
            print(item)

def main():
    # Example input list and number of repetitions
    input_list = ['apple', 'banana', 'cherry']
    n = 3
    
    # Call the function to print the elements
    print_n_times(input_list, n)

if __name__ == "__main__":
    main()
