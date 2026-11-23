def find_Average_Of_Cube(n):
    # Initialize the sum variable to store the total of cubes
    sum = 0
    # Iterate through numbers from 1 to n
    for i in range(1, n + 1):
        # Add the cube of the current number to the sum
        sum += i * i * i
    # Return the average of the cubes, rounded to 6 decimal places
    return round(sum / n, 6)
