import re

EMAIL = re.compile(r"[\w.+%-]+@[\w.-]+\.\w{2,}")
PHONE = re.compile(r"(?<!\w)\+?\(?\d(?:[ ().-]*\d){6,14}(?!\d)")

def mask(text):
    return PHONE.sub("[PHONE]", EMAIL.sub("[EMAIL]", text))
