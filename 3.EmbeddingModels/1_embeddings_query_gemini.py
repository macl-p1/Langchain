from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2", output_dimensionality=32)

vector = embeddings.embed_query("What is RAG?")

print("Number of dimensions:", len(vector))
print("First 5 values:", vector[:5])
