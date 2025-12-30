from langchain_openai import ChatOpenAI
import os

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("API key missing")

api_key = api_key.strip()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=api_key
)

print(llm.invoke("say hello"))
