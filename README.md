# Credit Card Statement Parser

A Python-based tool to extract key information from credit card PDF statements.

## Features
- Supports multiple credit card issuers (HDFC, ICICI)
- Extracts 5 key data points:
  - Card Issuer
  - Card Last 4 Digits
  - Billing Cycle
  - Payment Due Date
  - Total Amount Due
- Handles real-world PDF formats using regex-based parsing

## Tech Stack
- Python
- pdfplumber
- Regex
- Pandas

## How to Run
```bash
pip install pdfplumber pandas regex
python main.py
