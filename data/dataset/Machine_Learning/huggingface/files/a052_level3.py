def get_max_occuring_char(str1):
    # Define the size of the ASCII table
    ASCII_SIZE = 256
    # Initialize a counter array with zeros
    ctr = [0] * ASCII_SIZE
    # Set initial maximum occurrence to -1
    max = -1
    # Initialize the character to store the result
    ch = ''
    # Count the frequency of each character in the string
    for i in str1:
        ctr[ord(i)] += 1
    # Find the character with the maximum frequency
    for i in str1:
        if max < ctr[ord(i)]:
            max = ctr[ord(i)]
            ch = i
    # Return the character with the highest frequency
    return ch
