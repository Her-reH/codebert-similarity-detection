def get_adjacent_coordinates(coord: tuple[int, int]) -> list[tuple[int, int]]:
    """
    Extract all the adjacent coordinates of the given coordinate tuple.

    Parameters:
    coord (tuple[int, int]): A tuple representing the (x, y) coordinate.

    Returns:
    list[tuple[int, int]]: A list of tuples representing all adjacent coordinates.
    """
    x, y = coord  # Unpack the coordinate tuple

    # Define all possible adjacent directions (8 directions in total)
    directions = [
        (-1, -1), (-1, 0), (-1, 1),  # Top-left, Top, Top-right
        (0, -1),          (0, 1),   # Left,       Right
        (1, -1),  (1, 0), (1, 1)    # Bottom-left, Bottom, Bottom-right
    ]

    # Calculate adjacent coordinates by adding direction offsets
    adjacent_coords = [(x + dx, y + dy) for dx, dy in directions]

    return adjacent_coords


# Example usage
if __name__ == "__main__":
    # Test cases
    test_coords = [
        (0, 0),  # Edge case: origin
        (2, 3),  # General case
        (-1, -1) # Negative coordinates
    ]

    for coord in test_coords:
        result = get_adjacent_coordinates(coord)
        print(f"Input: {coord}")
        print(f"Adjacent coordinates: {result}")
        print("---")
