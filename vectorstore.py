from pinecone import Pinecone, ServerlessSpec
from dotenv import load_dotenv
import os

load_dotenv()

# =========================================================
# PINECONE INIT
# =========================================================

pc = Pinecone(
    api_key=os.getenv("PINECONE_API_KEY")
)

index_name = "rag-chatbot"

# =========================================================
# CREATE INDEX IF NOT EXISTS
# =========================================================

existing_indexes = [index.name for index in pc.list_indexes()]

if index_name not in existing_indexes:

    pc.create_index(
        name=index_name,
        dimension=384,
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1"
        )
    )

# =========================================================
# CONNECT INDEX
# =========================================================

index = pc.Index(index_name)

# =========================================================
# STORE VECTORS
# =========================================================

def store_vectors(vectors):

    index.upsert(vectors=vectors)

    print("Vectors Stored Successfully")


# =========================================================
# SEARCH VECTORS
# =========================================================

def search_vectors(query_embedding, top_k=5):

    results = index.query(
        vector=query_embedding,
        top_k=top_k,
        include_metadata=True
    )

    return results