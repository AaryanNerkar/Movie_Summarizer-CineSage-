from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()



embeddings=OpenAIEmbeddings(
    model = 'text-embedding-3-large',
   dimensions =64 
)

texts=[
        "LangGraph is a library for building stateful",
        "multi-actor applications with LLMs"

]

vector = embeddings.embed_documents(texts)

print(vector)