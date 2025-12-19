import re

def extract_total(text):
    match = re.search(r'Total\s*[:₹$]?\s*(\d+\.?\d*)', text)
    return match.group(1) if match else "Not Found"

def extract_date(text):
    match = re.search(r'\d{2}/\d{2}/\d{4}', text)
    return match.group() if match else "Not Found"
