from urllib.parse import urlparse

def validate_url(url):
    """
    Check if the given string is a valid URL.
    :param url: The string to validate
    :return: True if valid, False otherwise
    """
    if not url:
        return False
    try:
        result = urlparse(url)
        return all([result.scheme in ['http', 'https'], result.netloc])
    except:
        return False
