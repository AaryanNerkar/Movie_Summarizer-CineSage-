from langchain_google_genai import GoogleGenerativeAIEmbeddings

from dotenv import load_dotenv

load_dotenv()


embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview")

texts=[
        "LangGraph is a library for building stateful",
        "multi-actor applications with LLMs"

]

vector = embeddings.embed_documents(texts)

print(vector)