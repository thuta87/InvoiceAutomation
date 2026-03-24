# parser/invoice_parser.py

from .field_extractors import *
from .table_parser import extract_line_items

def parse_invoice(text: str):

    invoice = {}

    invoice_type = detect_invoice_type(text)

    invoice["invoice_type"] = invoice_type
    invoice["invoice_no"] = extract_invoice_no(text)
    invoice["date"] = extract_date(text)
    invoice["job_no"] = extract_job_no(text)

    if invoice_type == "AR":
        invoice["customer"] = extract_customer(text)
        invoice["vendor"] = None
    else:
        invoice["vendor"] = extract_vendor(text)
        invoice["customer"] = extract_customer(text)

    invoice["currency"] = extract_currency(text)

    invoice["vat"] = extract_vat(text)
    invoice["wht"] = extract_wht(text)
    invoice["total"] = extract_total_amount(text)

    invoice["items"] = extract_line_items(text)
    #invoice["items"] = parse_invoice_items(text)

    return invoice