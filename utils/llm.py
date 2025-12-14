from langchain_mistralai.chat_models import ChatMistralAI
import os
from dotenv import load_dotenv
load_dotenv()

llm = ChatMistralAI(
    api_key=os.getenv("MISTRAL_API_KEY"),
    model="mistral/mistral-small-latest",
    temperature=0.1,
    max_tokens=1000,
)