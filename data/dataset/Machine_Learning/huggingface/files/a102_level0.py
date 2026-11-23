import re

def find_adverbs(sentence: str) -> list:
    """
    Find all adverbs and their positions in a given sentence using regex.

    Parameters:
    sentence (str): The input sentence to search for adverbs.

    Returns:
    list: A list of tuples, where each tuple contains the adverb and its start and end positions.
          Example: [('quickly', 10, 17), ('very', 20, 24)]
    """
    # Handle edge case: empty sentence
    if not sentence:
        return []

    # Define a regex pattern to match adverbs (words ending with 'ly')
    # This pattern assumes adverbs are words ending with 'ly' and are standalone words
    adverb_pattern = r'\b\w+ly\b'

    # Find all matches and their positions in the sentence
    matches = re.finditer(adverb_pattern, sentence)

    # Extract the adverb and its start and end positions
    results = [(match.group(), match.start(), match.end()) for match in matches]

    return results

# Example usage
if __name__ == "__main__":
    test_sentences = [
        "She quickly ran to the store.",  # Normal case
        "He spoke very softly and carefully.",  # Multiple adverbs
        "The cat sat on the mat.",  # No adverbs
        "",  # Empty sentence
        "The slowly moving car was very old.",  # Adverbs with punctuation
        "They happily danced all night long."  # Adverb at the end
    ]

    for sentence in test_sentences:
        adverbs = find_adverbs(sentence)
        print(f"Sentence: {sentence}")
        print("Adverbs and their positions:")
        for adverb, start, end in adverbs:
            print(f"  '{adverb}' at position {start}-{end}")
        print("---")
