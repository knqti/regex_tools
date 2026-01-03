import re

def find_phone_numbers(text: str) -> list:
    '''Find phone numbers within a string

    Args:
        text (str): String to search

    Returns:
        list: List of phone numbers found (removes extensions)
    '''    
    pattern = r'''
        (?:^|\s)    # start or whitespace
        (           # start capture group
        \(?         # optional (
        \d{3}       # 3 digits
        [)._-]?     # optional separator
        \s?         # optional whitespace
        \d{3}       # 3 digits
        [._-]?      # optional separator
        \d{4}       # 4 digits
        )           # end capture group
    '''

    regex_obj = re.compile(pattern, re.VERBOSE)
    matches = regex_obj.findall(text)

    return matches
