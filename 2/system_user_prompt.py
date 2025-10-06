# ---------------------------
# system_user_prompt.py
# ---------------------------
# 修仙比喻：教法寶辨別修士意圖
from langchain.prompts.chat import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
# 1. 載入環境變數
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

system_msg = SystemMessagePromptTemplate.from_template(
    "你是都市修仙者的 AI 助手，只回答與法術、修煉相關的問題。"
)
human_msg = HumanMessagePromptTemplate.from_template("{user_input}")

prompt = ChatPromptTemplate.from_messages([system_msg, human_msg])

user_input = "如何快速提升修煉效率？"
messages = prompt.format_messages(user_input=user_input)

llm = ChatOpenAI(model_name="llama-3.1-8b-instant", openai_api_key=GROQ_API_KEY, temperature=0)

response = llm.invoke(messages)

print("法寶回覆：")
print(response.content)
