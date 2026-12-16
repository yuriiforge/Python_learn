import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise SystemExit("GOOGLE_API_KEY is missing. Add it to the .env file.")

model = init_chat_model(
    model="gemini-3.8-flash",
    model_provider="google_genai",
    api_key=GOOGLE_API_KEY
)

response = model.invoke("Hey, how're you today?")
print(response.text)
