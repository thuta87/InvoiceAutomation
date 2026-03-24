# parser/table_parser.py

import re


def extract_line_items(text: str):
    items = []
    lines = text.split("\n")

    start = False

    for line in lines:
        #line_upper = line.upper()
        line_upper = line.upper().replace("TTEM", "ITEM")

        # Start table (more flexible)
        if "ITEM" in line_upper and "INFORMATION" in line_upper:
            start = True
            continue

        # End table
        if "SUB TOTAL" in line_upper or "VAT AMT" in line_upper:
            break

        if start:
            line = line.strip()

            if len(line) < 10:
                continue

            parsed = parse_row(line)

            if parsed:
                items.append(parsed)

    return items


def parse_row(line: str):
    """
    Handles rows like:
    SFC SEA FREIGHT CHARGES 1.00 200.00 USD 29.07 EXM 1% 5,814.00
    """

    tokens = line.split()

    if len(tokens) < 6:
        return None

    # Step 1: find currency position
    currency_idx = None
    for i, t in enumerate(tokens):
        if t in ["THB", "USD"]:
            currency_idx = i
            break

    if currency_idx is None:
        return None

    try:
        # Step 2: Extract values based on position
        amount = float(tokens[-1].replace(",", ""))

        currency = tokens[currency_idx]

        # Quantity & Unit Rate usually before currency
        quantity = float(tokens[currency_idx - 2])
        unit_rate = float(tokens[currency_idx - 1])

        # Description = everything before quantity
        description_tokens = tokens[:currency_idx - 2]

        # Remove item code (e.g., SFC, TL, SEA)
        if len(description_tokens) > 1:
            description = " ".join(description_tokens[1:])
        else:
            description = description_tokens[0]

        return {
            "description": description.strip(),
            "currency": currency,
            "quantity": quantity,
            "unit_rate": unit_rate,
            "amount": amount
        }

    except Exception:
        return None