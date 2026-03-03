import requests
import os

# Applied Materials CIK
CIK = "0000006951"

# Create folder to store filings
SAVE_FOLDER = "10Q_Filings"
os.makedirs(SAVE_FOLDER, exist_ok=True)

# SEC API URL (recent filings)
url = f"https://data.sec.gov/submissions/CIK{CIK}.json"

headers = {
    "User-Agent": "your_email@example.com"
}

response = requests.get(url, headers=headers)
data = response.json()

# Get recent filings
forms = data["filings"]["recent"]["form"]
accessions = data["filings"]["recent"]["accessionNumber"]

count = 0

for form, accession in zip(forms, accessions):
    if form == "10-Q" and count < 10:
        accession_clean = accession.replace("-", "")
        
        filing_url = f"https://www.sec.gov/Archives/edgar/data/{int(CIK)}/{accession_clean}/{accession}.txt"
        
        print("Downloading:", filing_url)
        
        filing_response = requests.get(filing_url, headers=headers)
        
        file_path = os.path.join(SAVE_FOLDER, accession + ".txt")
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(filing_response.text)
        
        count += 1

print("Done downloading 10 filings.")