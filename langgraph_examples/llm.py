from dotenv import load_dotenv

load_dotenv()
from os import getenv
from langchain_openai import ChatOpenAI

OPENAI_BASE_URL = getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
# Define the llm
llm = ChatOpenAI(model="gpt-4.1", base_url=OPENAI_BASE_URL)

__all__ = ["llm"]
