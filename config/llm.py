import httpx
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from config.settings import GROQ_API_KEY, OPENROUTER_API_KEY, MODEL_NAME_GROQ, MODEL_NAME_OPEN_ROUTER

client = httpx.Client(verify=False)

# llm = ChatGroq(
#     api_key=GROQ_API_KEY,
#     model=MODEL_NAME,
#     http_client=client
# )

llm = ChatOpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1",
    model=MODEL_NAME_OPEN_ROUTER,
    http_client=client
)