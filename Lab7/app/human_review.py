import re

SENSITIVE = re.compile(r"\b(loans?|credit|mortgages?|refunds?|hiring|fire|dismiss|diagnosis|кредит\w*|займ\w*|увол\w*|несие\w*)\b", re.I)

def needs_review(text):
    return bool(SENSITIVE.search(text))
