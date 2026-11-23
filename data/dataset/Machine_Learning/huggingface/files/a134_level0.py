import re

def find_words_by_length(text: str) -> dict:
    """
    Find all three, four, and five characters long words in the given string using regex.

    Parameters:
    text (str): The input string to search for words.

    Returns:
    dict: A dictionary with keys 'three', 'four', and 'five', containing lists of words of the respective lengths.
    """
    # Define regex patterns for words of specific lengths
    patterns = {
        'three': r'\b\w{3}\b',  # Matches exactly 3-character words
        'four': r'\b\w{4}\b',   # Matches exactly 4-character words
        'five': r'\b\w{5}\b'    # Matches exactly 5-character words
    }

    # Initialize a dictionary to store the results
    result = {'three': [], 'four': [], 'five': []}

    # Iterate through the patterns and find matches in the text
    for length, pattern in patterns.items():
        matches = re.findall(pattern, text)
        result[length] = matches

    return result

# Example usage
if __name__ == "__main__":
    test_string = "The cat jumped over the lazy dog and the fox ran quickly."
    result = find_words_by_length(test_string)

    print("Input string:", test_string)
    print("Three-letter words:", result['three'])
    print("Four-letter words:", result['four'])
    print("Five-letter words:", result['five'])
