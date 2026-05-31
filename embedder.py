from sentence_transformers import SentenceTransformer

# =========================================================
# LOAD MODEL
# =========================================================

print("Loading Embedding Model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Model Loaded Successfully")

# =========================================================
# EMBED CHUNKS
# =========================================================

def embed_chunks(chunks):

    embeddings = model.encode(chunks)

    return embeddings