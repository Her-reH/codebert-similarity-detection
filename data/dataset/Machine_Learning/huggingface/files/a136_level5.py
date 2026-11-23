import re

def check_url_validity(url):
    """
    Check if the given string is a valid URL.
    :param url: The string to validate
    :return: True if the string is a valid URL, False otherwise
    """
    pattern = re.compile(
        r"^(http|https)://(www\.)?"  # Protocol and optional www
        r"[a-zA-Z0-9@:%._\+~#?&//=]+"  # Domain and path
        r"\.[a-z]{2,6}\b([-a-zA-Z0-9@:%._\+~#?&//=]*)$"  # Top-level domain
    )
    if url is None:
        return False
    return bool(pattern.match(url))
