
import csv

def text_to_csv(text_path, csv_path):
    with open(text_path, "r") as text_file, open(csv_path, "w", newline='') as csv_file:
        reader = text_file.readlines()
        writer = csv.writer(csv_file)
        for row in reader:
            writer.writerow([row.strip()])
        print(f"CSV file created: {csv_path}")

if __name__ == "__main__":
    text_path = "output.txt"
    csv_path = "output.csv"
    text_to_csv(text_path, csv_path)