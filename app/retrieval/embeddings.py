from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("open ai api key here"))

def get_embedding(text: str):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding
