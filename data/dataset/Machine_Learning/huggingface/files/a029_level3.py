MAX = 1000  # Maximum allowed length for the string

def replace_spaces(string):
    # Remove leading and trailing spaces from the string
    string = string.strip()
    # Calculate the original length of the string
    i = len(string)
    # Count the number of spaces in the string
    space_count = string.count(' ')
    # Compute the new length after replacing spaces with '%20'
    new_length = i + space_count * 2
    # Check if the new length exceeds the maximum allowed length
    if new_length > MAX:
        return -1
    # Initialize the index for the new string
    index = new_length - 1
    # Convert the string to a list for easier manipulation
    string = list(string)
    # Append placeholder characters to extend the list to the new length
    for f in range(i - 2, new_length - 2):
        string.append('0')
    # Iterate through the string in reverse to replace spaces with '%20'
    for j in range(i - 1, 0, -1):
        if string[j] == ' ':
            string[index] = '0'
            string[index - 1] = '2'
            string[index - 2] = '%'
            index -= 3
        else:
            string[index] = string[j]
            index -= 1
    # Convert the list back to a string and return it
    return ''.join(string)
