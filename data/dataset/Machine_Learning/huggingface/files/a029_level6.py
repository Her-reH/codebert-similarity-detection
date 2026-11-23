MAX_LENGTH = 1000

def replace_spaces(text):
    # Remove leading and trailing spaces
    text = text.strip()
    
    # Calculate the number of spaces in the string
    space_count = text.count(' ')
    
    # Calculate the new length after replacing spaces with '%20'
    new_length = len(text) + space_count * 2
    
    # Check if the new length exceeds the maximum allowed length
    if new_length > MAX_LENGTH:
        return -1
    
    # Create a list to store the result
    result = []
    
    # Iterate through the original string
    for char in text:
        if char == ' ':
            # Replace space with '%20'
            result.append('%20')
        else:
            # Keep the character as is
            result.append(char)
    
    # Join the list into a string and return
    return ''.join(result)
