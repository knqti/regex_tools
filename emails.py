import re

def find_emails(text: str, domain: str=None) -> list:
    '''Find email addresses within a string.

    Args:
        text (str): String to search
        domain (str, optional): Specify a specific domain to search (ie, "gmail.com"). Defaults to None.

    Returns:
        list: List of emails found
    '''
    if domain:
        pattern = rf'\b[a-zA-Z0-9.?!{{}}~_+/=%$#`|^*-]+@{re.escape(domain)}\b'
    else:
        pattern = r'''
            \b                              # word boundary
            [a-zA-Z0-9.?!{}~_+/=%$#`|^*-]+  # username
            @                               # @ symbol
            [a-zA-Z0-9]+                    # domain name
            \.                              # . symbol
            [a-zA-Z]+                       # top-level domain
            \b                              # word boundary
        '''

    regex_obj = re.compile(pattern, re.VERBOSE)
    matches = regex_obj.findall(text)
    
    return matches
