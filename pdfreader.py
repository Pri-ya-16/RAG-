from pdfreader import read_pdf
from typing import List

pdf_path = "resources/HRPolicy.pdf"

def run():
    # Read HR Policy PDF and extract text
    pages = read_pdf(pdf_path)

    print(f"Extracted {len(pages)} pages from the PDF.")
    print("First page content:")

    print(pages[0] if pages else "No pages extracted.")


if __name__ == "__main__":
    run()