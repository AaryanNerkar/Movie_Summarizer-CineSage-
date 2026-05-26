from dotenv import load_dotenv
import os
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model(
    "groq:meta-llama/llama-prompt-guard-2-86m"
)

response = model.invoke("Who is Aaryan Nerkar of PCCOE?")

print(response.content)
