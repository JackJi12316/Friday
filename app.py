import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatZhipuAI
from langchain_core.prompts import PromptTemplate


load_dotenv(override=True)
ZHIPU_API_KEY = os.getenv("ZHIPU_API_KEY")
# glm-4.7-flash

model = "glm-4.7-flash"

llm = ChatZhipuAI(
    model=model,
    api_key=ZHIPU_API_KEY,
)

template = PromptTemplate.from_template(
    "你好，请用中文回答以下问题：{question}"
)
# print(llm.invoke("你好").content)

question = "勾股定理是什么？"

for chunk in llm.stream(template.format(question=question)):
    print(chunk.text, end="", flush=True)


