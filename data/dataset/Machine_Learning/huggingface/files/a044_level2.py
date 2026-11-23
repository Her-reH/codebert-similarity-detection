rows = 3
cols = 3

def minimum_cost(cost_matrix, rows_count, cols_count):
    total_cost = [[0 for x in range(cols)] for x in range(rows)]
    total_cost[0][0] = cost_matrix[0][0]
    
    for i in range(1, rows_count + 1):
        total_cost[i][0] = total_cost[i - 1][0] + cost_matrix[i][0]
        
    for j in range(1, cols_count + 1):
        total_cost[0][j] = total_cost[0][j - 1] + cost_matrix[0][j]
        
    for i in range(1, rows_count + 1):
        for j in range(1, cols_count + 1):
            total_cost[i][j] = min(total_cost[i - 1][j - 1], total_cost[i - 1][j], total_cost[i][j - 1]) + cost_matrix[i][j]
    
    return total_cost[rows_count][cols_count]
