# parser/field_extractors.py

import re
from datetime import datetime


def clean_text(text: str) -> str:
    return text.replace("\n", " ").strip()


# ---------------------------
# Invoice Type
# ---------------------------
def detect_invoice_type(text: str) -> str:
    if "PAYMENT VOUCHER" in text.upper():
        return "AP"
    elif "INVOICE" in text.upper():
        return "AR"
    return "UNKNOWN"


# ---------------------------
# Invoice Number
# ---------------------------
def extract_invoice_no(text: str):
    patterns = [
        r'EDUIV\d+',   # AR
        r'PI\d+'       # AP
    ]

    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group()

    return None


# ---------------------------
# Job Number
# ---------------------------
def extract_job_no(text: str):
    pattern = r'[A-Z]{3,}\d{8}-\d{2}'
    match = re.search(pattern, text)
    return match.group() if match else None


# ---------------------------
# Date
# ---------------------------
def extract_date(text: str):
    patterns = [
        r'\d{2}/[A-Za-z]{3}/\d{4}',  # 29/Jul/2025
        r'\d{2}-[A-Za-z]{3}-\d{4}'   # 29-Jul-2025
    ]

    for p in patterns:
        match = re.search(p, text)
        if match:
            try:
                return datetime.strptime(match.group(), "%d/%b/%Y").strftime("%Y-%m-%d")
            except:
                try:
                    return datetime.strptime(match.group(), "%d-%b-%Y").strftime("%Y-%m-%d")
                except:
                    return match.group()

    return None


# ---------------------------
# Customer / Vendor
# ---------------------------
def extract_customer(text: str):

    # Try known label
    match = re.search(r'CUSTOMER NAME\s*:\s*(.+)', text)
    if match:
        return match.group(1).strip()

    # fallback (AR invoice TO:)
    match = re.search(r'TO\s*:\s*(.+)', text)
    if match:
        return match.group(1).strip()

    return None


def extract_vendor(text: str):

    match = re.search(r'PAY TO\s*(.+)', text)
    if match:
        return match.group(1).strip()

    return None


# ---------------------------
# Currency
# ---------------------------
def extract_currency(text: str):

    match = re.search(r'CURR\s*:\s*(\w+)', text)
    if match:
        return match.group(1)

    return "THB"  # default


# ---------------------------
# Total Amount (Important)
# ---------------------------
def extract_total_amount(text: str):

    # Priority: NET AMOUNT (AP)
    match = re.search(r'NET AMOUNT.*?([\d,]+\.\d{2})', text)
    if match:
        return float(match.group(1).replace(",", ""))

    # AR total (last big number)
    matches = re.findall(r'(\d{1,3}(?:,\d{3})*\.\d{2})', text)

    if matches:
        return float(matches[-1].replace(",", ""))

    return None


# ---------------------------
# VAT
# ---------------------------
def extract_vat(text: str):

    match = re.search(r'VAT.*?([\d,]+\.\d{2})', text)
    if match:
        return float(match.group(1).replace(",", ""))

    return None


# ---------------------------
# WHT
# ---------------------------
def extract_wht(text: str):

    matches = re.findall(r'LESS WHT.*?([\d,]+\.\d{2})', text)

    if matches:
        return sum([float(x.replace(",", "")) for x in matches])

    return None