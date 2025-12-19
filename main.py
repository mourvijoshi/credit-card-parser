import re
import pandas as pd
from parser import extract_text
from patterns import patterns

def parse_statement(pdf_path, issuer):
    text = extract_text(pdf_path)
    result = {"Issuer": issuer}

    for field, pattern in patterns[issuer].items():
        match = re.search(pattern, text)
        result[field] = match.group(1).strip() if match else "Not Found"

    return result

data = []

files = {
    "HDFC": "statements/hdfc.pdf",
    "ICICI": "statements/icici.pdf"
}

for issuer, path in files.items():
    data.append(parse_statement(path, issuer))

df = pd.DataFrame(data)
df.to_csv("output.csv", index=False)

print("\nExtraction Completed ✅\n")
print(df)
