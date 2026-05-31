from embedder import embed_User_query
from vectorstore import search_in_pinecone

from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def process_user_query(query):

    # Convert query to embedding
    query_vector = embed_User_query(query)

    # Retrieve relevant chunks
    matched_chunks = search_in_pinecone(query_vector)

    # Combine chunks into context
    context = "\n".join(matched_chunks)

    # Create prompt
    prompt = f"""
You are an HR assistant chatbot.

Answer the user's question only using the provided context.

Context:
{context}

Question:
{query}
"""

    # Generate answer using Groq
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response.choices[0].message.content

    print("\nAnswer:\n")
    return answer


if __name__ == "__main__":

    user_query = input("Ask your question: ")

    process_user_query(user_query)