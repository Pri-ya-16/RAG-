# =========================================================
# IMPORTS
# =========================================================

import os

from pypdf import PdfReader

from chunker import chunk_pages

from embedder import embed_chunks

from vectorstore import store_in_pinecone


# =========================================================
# PDF FOLDER PATH
# =========================================================

PDF_FOLDER = r"E:\rag_chatbot\resources"


# =========================================================
# READ SINGLE PDF
# =========================================================

def read_pdf(pdf_path):

    reader = PdfReader(pdf_path)

    pages = []

    for page in reader.pages:

        text = page.extract_text()

        if text:

            # Clean text
            text = text.replace("\n", " ")

            text = " ".join(text.split())

            pages.append(text)

    return pages


# =========================================================
# READ ALL PDFs
# =========================================================

def read_all_pdfs(folder_path):

    all_pages = []

    # Loop through all files
    for file in os.listdir(folder_path):

        # Check PDF
        if file.endswith(".pdf"):

            pdf_path = os.path.join(folder_path, file)

            print(f"Reading: {file}")

            pages = read_pdf(pdf_path)

            all_pages.extend(pages)

    return all_pages


# =========================================================
# MAIN FUNCTION
# =========================================================

def run():

    # =====================================
    # READ ALL PDF FILES
    # =====================================

    pages = read_all_pdfs(PDF_FOLDER)

    print(f"Total Pages: {len(pages)}")


    # =====================================
    # CHUNK TEXT
    # =====================================

    chunks = chunk_pages(pages)

    print(f"Total Chunks: {len(chunks)}")


    # =====================================
    # CREATE EMBEDDINGS
    # =====================================

    embeddings = embed_chunks(chunks)


    # =====================================
    # STORE IN PINECONE
    # =====================================

    store_in_pinecone(chunks, embeddings)

    print("Data Stored Successfully")


# =========================================================
# RUN
# =========================================================

if __name__ == "__main__":

    run()