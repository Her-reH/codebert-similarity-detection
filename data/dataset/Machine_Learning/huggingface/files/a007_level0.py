def filter_student_dimensions(students: dict, min_height: float, min_width: float) -> dict:
    """
    Filters students based on minimum height and width requirements.

    Parameters:
    students (dict): A dictionary where keys are student names and values are dictionaries
                     containing 'height' and 'width' keys.
    min_height (float): The minimum height requirement.
    min_width (float): The minimum width requirement.

    Returns:
    dict: A dictionary of students who meet the height and width requirements.
    """
    # Initialize an empty dictionary to store filtered students
    filtered_students = {}

    # Iterate through each student in the input dictionary
    for name, dimensions in students.items():
        # Check if the student meets the height and width requirements
        if dimensions['height'] >= min_height and dimensions['width'] >= min_width:
            # Add the student to the filtered dictionary
            filtered_students[name] = dimensions

    return filtered_students


# Example usage
if __name__ == "__main__":
    # Sample input dictionary of students
    students = {
        "Alice": {"height": 160, "width": 50},
        "Bob": {"height": 170, "width": 60},
        "Charlie": {"height": 155, "width": 55},
        "David": {"height": 180, "width": 65}
    }

    # Filter students with minimum height of 165 and minimum width of 55
    min_height = 165
    min_width = 55
    result = filter_student_dimensions(students, min_height, min_width)

    # Print the filtered results
    print("Filtered Students:")
    for name, dimensions in result.items():
        print(f"{name}: Height = {dimensions['height']}, Width = {dimensions['width']}")
