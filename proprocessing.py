import re

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\u0600-\u06FF\s]', '', text)
    return text