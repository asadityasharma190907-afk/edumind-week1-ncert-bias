import PyPDF2
import os
import json

DATA_FOLDER = r"C:\Users\asadi\edumind-week1\data"
OUTPUT_FILE = r"C:\Users\asadi\edumind-week1\data\extracted_texts.json"

PDF_MAP = {
    "fees101.pdf": "Class10_Eco_Ch1_Development",
    "fees102.pdf": "Class10_Eco_Ch2_Sectors",
    "fees103.pdf": "Class10_Eco_Ch3_Money",
    "fees104.pdf": "Class10_Eco_Ch4_Globalisation",
    "jess201.pdf": "Class6_SST_Ch1",
    "jess202.pdf": "Class6_SST_Ch2",
    "jess203.pdf": "Class6_SST_Ch3",
    "jess204.pdf": "Class6_SST_Ch4",
    "jess205.pdf": "Class6_SST_Ch5",
}

SCIENCE_FOLDER = os.path.join(DATA_FOLDER, "hecu1dd")
for i in range(1, 14):
    fname = f"hecu1{str(i).zfill(2)}.pdf"
    PDF_MAP[fname] = f"Class8_Science_Ch{i}"

def extract_text(pdf_path):
    text = ""
    try:
        with open(pdf_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        print(f"  ERROR: {e}")
    return text

results = {}

print("=== EXTRACTING TEXT FROM ALL PDFS ===\n")

for filename, label in PDF_MAP.items():
    if "hecu" in filename:
        path = os.path.join(SCIENCE_FOLDER, filename)
    else:
        path = os.path.join(DATA_FOLDER, filename)

    if not os.path.exists(path):
        print(f"SKIP (not found): {filename}")
        continue

    print(f"Processing: {label}...")
    text = extract_text(path)
    results[label] = text
    print(f"  {len(text)} characters extracted")

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print(f"\nDone. {len(results)} chapters saved to extracted_texts.json")
