
import PyPDF2
import csv

def pdf_to_excel(pdf_path, csv_path):
    with open(pdf_path, "rb") as pdf_file, open(csv_path, "w", newline='') as csv_file:
        reader = PyPDF2.PdfReader(pdf_file)
        writer = csv.writer(csv_file)
        for page in reader.pages:
            text = page.extract_text()
            writer.writerow([text])
        print(f"CSV file created: {csv_path}")

if __name__ == "__main__":
    pdf_path = "Project Description.pdf"
    csv_path = "output.csv"
    pdf_to_excel(pdf_path, csv_path)