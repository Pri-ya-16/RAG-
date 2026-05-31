from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware

import os

from pypdf import PdfReader

from chunker import chunk_pages
from embedder import embed_chunks
from vectorstore import store_vectors, search_vectors

# =========================================================
# FASTAPI APP
# =========================================================

app = FastAPI()

# =========================================================
# CORS
# =========================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================================================
# HOME
# =========================================================

@app.get("/")
def home():

    return {
        "message": "Backend Running Successfully"
    }

# =========================================================
# UPLOAD PDF
# =========================================================

@app.post("/upload")
async def upload_pdf(
    user_id: str = Form(...),
    file: UploadFile = File(...)
):

    # Save PDF
    os.makedirs("uploads", exist_ok=True)

    pdf_path = f"uploads/{file.filename}"

    with open(pdf_path, "wb") as f:
        f.write(await file.read())

    # Read PDF
    reader = PdfReader(pdf_path)

    full_text = ""

    for page in reader.pages:

        text = page.extract_text()

        if text:
            full_text += text + "\n"

    # Chunk text
    chunks = chunk_pages(full_text)

    print("Total Chunks:", len(chunks))

    # Create embeddings
    embeddings = embed_chunks(chunks)

    # Prepare vectors
    vectors = []

    for i, chunk in enumerate(chunks):

        vectors.append({
            "id": f"{user_id}-{i}",
            "values": embeddings[i].tolist(),
            "metadata": {
                "text": chunk,
                "user_id": user_id
            }
        })

    # Store vectors
    store_vectors(vectors)

    return {
        "message": "PDF Uploaded Successfully",
        "chunks": len(chunks)
    }

# =========================================================
# ASK QUESTION
# =========================================================

@app.post("/ask")
async def ask_question(question: str = Form(...)):

    # Embed question
    query_embedding = embed_chunks([question])[0].tolist()

    # Search vectors
    results = search_vectors(query_embedding)

    # Extract texts
    contexts = []

    for match in results["matches"]:

        contexts.append(match["metadata"]["text"])

    return {
        "question": question,
        "retrieved_chunks": contexts
    }