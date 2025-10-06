# ---------------------------
# constraints_examples.py
# ---------------------------
# 修仙比喻：法師施法前先設置法陣保護符

from langchain.prompts.chat import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
# 1. 載入環境變數
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
llm = ChatOpenAI(model_name="llama-3.1-8b-instant", openai_api_key=GROQ_API_KEY, temperature=0)

system_template = """
你是一名都市修仙者的法寶指導老師。
請用不超過50字回答，並且只提供修煉相關建議。
"""

example_user = "我要提升法力，但不想受傷。"
example_assistant = "持續練習基本心法，配合冥想，法力會穩定增長。"

system_msg = SystemMessagePromptTemplate.from_template(system_template)
human_msg = HumanMessagePromptTemplate.from_template("{user_input}")

prompt = ChatPromptTemplate.from_messages([system_msg, human_msg])

user_input = "如何快速掌握 AI Context Engineering？"
messages = prompt.format_messages(user_input=user_input)
response = llm.invoke(messages)

print("法陣啟動回覆：")
print(response.content)
