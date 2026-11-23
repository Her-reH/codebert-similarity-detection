import re

def check_valid_url(url_string):
    pattern = ("((http|https)://)(www.)?" +
               "[a-zA-Z0-9@:%._\\+~#?&//=]" +
               "{2,256}\\.[a-z]" +
               "{2,6}\\b([-a-zA-Z0-9@:%" +
               "._\\+~#?&//=]*)")
    compiled_pattern = re.compile(pattern)
    if (url_string == None):
        return False
    if(re.search(compiled_pattern, url_string)):
        return True
    else:
        return False
