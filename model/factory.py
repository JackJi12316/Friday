import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatZhipuAI


load_dotenv(override=True)
ZHIPU_API_KEY = os.getenv("ZHIPU_API_KEY")
# glm-4.7-flash

model = "glm-4.7-flash"

main_agent = ChatZhipuAI(
    model=model,
    api_key=ZHIPU_API_KEY,
)


