# ---------------------------
# interactive_prompt.py
# ---------------------------
# 修仙比喻：修士與法寶共同練習法術，體驗即時反饋
from langchain.prompts.chat import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate

from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
# 1. 載入環境變數
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
llm = ChatOpenAI(model_name="llama-3.1-8b-instant", openai_api_key=GROQ_API_KEY, temperature=0)


system_msg = SystemMessagePromptTemplate.from_template(
    "你是都市修仙者的 AI 法寶，回答時保持簡單並附帶修煉建議。"
)
human_msg = HumanMessagePromptTemplate.from_template("{user_input}")

prompt = ChatPromptTemplate.from_messages([system_msg, human_msg])

print("=== 都市修仙互動練功開始 ===")
while True:
    user_input = input("修士請輸入問題 (exit 離開)：")
    if user_input.lower() == "exit":
        break
    messages = prompt.format_messages(user_input=user_input)
    response = llm.invoke(messages)
    print(f"法寶回覆：{response.content}\n")
