R = 3
C = 3

def min_cost(cost, m, n):
    # Initialize the table that will hold minimum costs
    tc = [[0 for column in range(C)] for row in range(R)]
    tc[0][0] = cost[0][0]

    # Populate the first column of the table
    for row in range(1, m + 1):
        tc[row][0] = tc[row - 1][0] + cost[row][0]

    # Populate the first row of the table
    for column in range(1, n + 1):
        tc[0][column] = tc[0][column - 1] + cost[0][column]

    # Populate the rest of the table using the minimum cost logic
    for row in range(1, m + 1):
        for column in range(1, n + 1):
            tc[row][column] = min(tc[row - 1][column], tc[row][column - 1], tc[row - 1][column - 1]) + cost[row][column]

    return tc[m][n]
