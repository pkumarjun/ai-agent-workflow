from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL_NAME_GROQ = "llama-3.3-70b-versatile"
MODEL_NAME_OPEN_ROUTER = "openai/gpt-oss-20b:free"