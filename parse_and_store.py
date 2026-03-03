import os
from bs4 import BeautifulSoup

RAW_FOLDER = "10Q_Filings"
CLEAN_FOLDER = "10Q_Cleaned"

os.makedirs(CLEAN_FOLDER, exist_ok=True)

def clean_filing(file_path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # Remove everything before main document
    if "<DOCUMENT>" in content:
        parts = content.split("<DOCUMENT>")
        main_doc = parts[1]  # Usually first document is main
    else:
        main_doc = content

    # Remove HTML tags
    soup = BeautifulSoup(main_doc, "html.parser")
    text = soup.get_text(separator="\n")

    return text


for filename in os.listdir(RAW_FOLDER):
    if filename.endswith(".txt"):
        raw_path = os.path.join(RAW_FOLDER, filename)

        print("Parsing:", filename)

        clean_text = clean_filing(raw_path)

        clean_path = os.path.join(CLEAN_FOLDER, filename)

        with open(clean_path, "w", encoding="utf-8") as f:
            f.write(clean_text)

print("All files cleaned and saved.")