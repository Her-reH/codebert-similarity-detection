def find_max_sum(matrix): 
    highest_sum = -100000 
    for row in matrix: 
        current_sum = 0 
        for element in row: 
            current_sum += element      
        highest_sum = max(current_sum, highest_sum)     
    return highest_sum
