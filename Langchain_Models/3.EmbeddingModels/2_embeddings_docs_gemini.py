from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2", output_dimensionality=32)

documents = [
    "What is RAG?",
    "How does RAG work?",
    "What are the benefits of RAG?"
]

vectors = embeddings.embed_documents(documents)

for i, vector in enumerate(vectors):
    print(f"Document {i + 1} - Number of dimensions: {len(vector)}")
    print(f"Document {i + 1} - First 5 values: {vector[:5]}")
