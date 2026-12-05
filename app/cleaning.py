"""The cleaning from notebooks/02_clean.ipynb, so new messages are cleaned exactly like the training data."""
import html
import re

# Broken character sequences (from the file's mixed encodings) and what they should be.
FIXES = {
    "å£": "£", "Ì¼": "£",                         # pound sign
    "åÕ": "'", "\x89Û÷": "'", "\x89Ûª": "'",      # apostrophe
    "\x89ÛÒ": "-", "\x89Û_": "...",               # dash, "..."
    "Ì_": "u", "ÌÏ": "u",                         # "ü", SMS slang for "you"
    '\\"': '"', "\\": "",                         # escaped quotes that broke the CSV
}

# Order matters: links and prices contain digits, so they are replaced before plain numbers.
PLACEHOLDERS = {
    "URL":       r"https?://\S+|www\.\S+|\b\S+\.(?:com|net|org|co\.uk)\S*",
    "MONEY":     r"[£$]\s?\d[\d,.]*|\b\d+(?:\.\d+)?p\b",   # £1.50, $140, 150p
    "PHONE":     r"(?<!\d)0\d{9,10}(?!\d)",                # 0 followed by 9-10 digits
    "SHORTCODE": r"\b\d{5}\b",                            # 5-digit "text WIN to 87121" numbers
    "NUMBER":    r"\b\d+\b",                              # any other number
}


def fix_characters(text):
    for broken, fixed in FIXES.items():
        text = text.replace(broken, fixed)
    return re.sub(r"[^\x00-\x7f£]", "", text)


def decode_html(text):
    text = html.unescape(text)
    text = text.replace("<#>", " _NUMBER_ ")
    return re.sub(r"<(TIME|URL|EMAIL)>", r" _\1_ ", text)


def add_placeholders(text):
    for name, pattern in PLACEHOLDERS.items():
        text = re.sub(pattern, f" _{name}_ ", text)
    return text


def clean(text):
    text = add_placeholders(decode_html(fix_characters(text)))
    return re.sub(r"\s+", " ", text).strip()
