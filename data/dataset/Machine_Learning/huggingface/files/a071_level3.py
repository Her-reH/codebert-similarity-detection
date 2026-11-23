def bell_number(n):
    # Create a 2D list initialized with zeros
    bell = [[0 for i in range(n+1)] for j in range(n+1)]
    # Set the base case for the Bell triangle
    bell[0][0] = 1
    # Fill the Bell triangle using dynamic programming
    for i in range(1, n+1):
        # The first element of each row is the last element of the previous row
        bell[i][0] = bell[i-1][i-1]
        # Fill the rest of the row using the Bell triangle formula
        for j in range(1, i+1):
            bell[i][j] = bell[i-1][j-1] + bell[i][j-1]
    # Return the Bell number for the given n
    return bell[n][0]
