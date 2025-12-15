from openai import OpenAI
from app.retrieval.embeddings import get_embedding
from app.retrieval.vector_store import search
import os

client = OpenAI(api_key=os.getenv("open ai key"))

def answer_question(query: str):
    query_embedding = get_embedding(query)
    chunks = search(query_embedding)

    if not chunks:
        return "No relevant information found."

    context = "\n".join([c["content"] for c in chunks])

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": f"""
Answer the question using ONLY the context below.

Context:
{context}

Question:
{query}
"""
            }
        ]
    )

    return response.choices[0].message.content
