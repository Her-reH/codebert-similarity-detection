import re

def is_valid_url(url: str) -> bool:
    """
    Check if a given URL is valid using regex.

    Parameters:
    url (str): The URL to validate.

    Returns:
    bool: True if the URL is valid, False otherwise.
    """
    # Define a regex pattern for a valid URL
    # This pattern checks for:
    # 1. Optional protocol (http:// or https://)
    # 2. Domain name (e.g., example.com)
    # 3. Optional port number (e.g., :8080)
    # 4. Optional path (e.g., /path/to/resource)
    # 5. Optional query string (e.g., ?key=value)
    # 6. Optional fragment (e.g., #section)
    url_pattern = re.compile(
        r'^(https?:\/\/)?'  # Optional protocol (http:// or https://)
        r'([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}'  # Domain name
        r'(:[0-9]+)?'  # Optional port number
        r'(\/[^\s]*)?'  # Optional path
        r'(\?[^\s]*)?'  # Optional query string
        r'(#[^\s]*)?$'  # Optional fragment
    )

    # Use the regex pattern to match the URL
    return bool(url_pattern.match(url))

# Example usage
if __name__ == "__main__":
    test_urls = [
        "https://www.example.com",  # Valid URL
        "http://example.com/path?query=value#section",  # Valid URL
        "www.example.com",  # Valid URL (no protocol)
        "example.com",  # Valid URL (no protocol or www)
        "https://example.com:8080",  # Valid URL with port
        "ftp://example.com",  # Invalid protocol
        "example",  # Invalid URL (no domain)
        "https://example..com",  # Invalid URL (double dots)
        "https://example.com/path with spaces",  # Invalid URL (spaces in path)
    ]

    for url in test_urls:
        result = is_valid_url(url)
        print(f"URL: {url}")
        print(f"Valid: {result}")
        print("---")
