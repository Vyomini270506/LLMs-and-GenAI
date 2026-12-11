from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage,SystemMessage
import os
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
system=SystemMessage("You are a helpful assistant")
human=HumanMessage("Hello please guide me for llm engineeri advance level")
message=[system,human]
model = init_chat_model(
    "gemini-3.5-flash-lite",
    model_provider="google_genai",
    api_key=api_key
)
response = model.invoke(message)
print(response)