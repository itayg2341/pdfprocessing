
import os
import re
import pandas as pd


def extract_information(pdf_path):
    with open(pdf_path, 'r', encoding='latin-1') as f:
        text = f.read()

        # Regular expressions to extract data
        date_match = re.search(r"Date:\s+(\d{2}/\d{2}/\d{4})\n", text)
        invoice_match = re.search(r"Invoice:\s+(\d+)\n", text)
        total_match = re.search(r"Total:\s+([\d,.]+)\n", text)

        if not all([date_match, invoice_match, total_match]):
            return None  # Skip if any information is missing

        date = date_match.group(1)
        invoice = invoice_match.group(1)
        total = total_match.group(1).replace(',', '')

        return {"Date": date, "Invoice": invoice, "Total": total}


def main():
    data = []
    for filename in os.listdir('.'):
        if filename.startswith("rocky") and filename.endswith(".pdf"):
            info = extract_information(filename)
            if info:
                data.append(info)

    df = pd.DataFrame(data)
    df.to_csv("output.csv", index=False)


if __name__ == "__main__":
    main()