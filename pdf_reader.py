
import pdfplumber

def extract_text(pdf_path):
    pages = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                pages.append(page.extract_text())
    return "\n".join(pages)
