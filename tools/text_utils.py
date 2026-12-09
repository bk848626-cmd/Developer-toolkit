import re

def word_count(text):
    return len(text.split())

def reverse_text(text):
    return text[::-1]

def slugify(text):
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")

def normalize_spaces(text):
    return " ".join(text.split())
