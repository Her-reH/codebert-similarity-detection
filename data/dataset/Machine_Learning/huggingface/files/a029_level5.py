MAX = 1000

def replace_spaces(string):
    string = string.strip()
    length = len(string)
    space_count = string.count(' ')
    new_length = length + space_count * 2
    
    if new_length > MAX:
        return -1
    
    string = list(string)
    string.extend(['0'] * (new_length - length))
    
    index = new_length - 1
    j = length - 1
    
    while j >= 0:
        if string[j] == ' ':
            string[index] = '0'
            string[index - 1] = '2'
            string[index - 2] = '%'
            index -= 3
        else:
            string[index] = string[j]
            index -= 1
        j -= 1
    
    return ''.join(string)
