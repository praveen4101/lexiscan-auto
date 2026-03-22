import pytesseract
from pdf2image import convert_from_path
import os
import glob

# Paths (Check if these match your PC)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
POPPLER_PATH = r'C:\Users\Praveenkumar S\Downloads\Release-25.12.0-0 (2)\poppler-25.12.0\Library\bin'

def process_all_pdfs():
    # 'data' folder-la irukkura ella .pdf files-aiyum edukkurom
    pdf_files = glob.glob("data/*.pdf")
    
    if not pdf_files:
        print("No PDF files found in data folder!")
        return

    print(f"Found {len(pdf_files)} PDFs. Starting batch process...")

    for pdf_path in pdf_files:
        output_txt = pdf_path.replace(".pdf", "_extracted.txt")
        
        # Check if file already exists (to save time)
        if os.path.exists(output_txt):
            print(f"Skipping {pdf_path}, already extracted.")
            continue
            
        print(f"Processing: {pdf_path}...")
        try:
            pages = convert_from_path(pdf_path, poppler_path=POPPLER_PATH)
            text_content = ""
            for page in pages:
                text_content += pytesseract.image_to_string(page) + "\n"
            
            with open(output_txt, "w", encoding="utf-8") as f:
                f.write(text_content)
            print(f"Done: {output_txt}")
        except Exception as e:
            print(f"Error processing {pdf_path}: {e}")

if __name__ == "__main__":
    process_all_pdfs()