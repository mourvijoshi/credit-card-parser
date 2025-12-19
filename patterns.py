patterns = {
    "HDFC": {
        "Card Last 4 Digits": r"XXXX\s+XXXX\s+XXXX\s+(\d{4})",
        "Billing Cycle": r"Statement Period\s*:\s*(.*)",
        "Payment Due Date": r"Payment Due Date\s*:\s*(.*)",
        "Total Amount Due": r"Total Amount Due\s*₹\s*([\d,]+\.\d{2})",
        "Issuer": r"HDFC"
    },

    "ICICI": {
        "Card Last 4 Digits": r"XXXX\s+XXXX\s+XXXX\s+(\d{4})",
        "Billing Cycle": r"Statement Period\s*(.*)",
        "Payment Due Date": r"Due Date\s*(.*)",
        "Total Amount Due": r"Total Due\s*₹([\d,]+\.\d{2})",
        "Issuer": r"ICICI"
    }
}
