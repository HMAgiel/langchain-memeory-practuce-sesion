from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os


load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7,
)

response = llm.invoke("Hello, how are you?")
print(response.content)