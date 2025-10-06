# ---------------------------
# context_management.py
# ---------------------------
# 修仙比喻：法寶記錄修煉經驗，提升法力循環效率

from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
# 1. 載入環境變數
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
llm = ChatOpenAI(model_name="llama-3.1-8b-instant", openai_api_key=GROQ_API_KEY, temperature=0)

previous_messages = [
    {"role": "system", "content": "你是都市修仙者的 AI 助手。"},
    {"role": "user", "content": "我昨天練了法力心法，但效果不穩定。"},
    {"role": "assistant", "content": "保持呼吸穩定，多練五分鐘冥想。"}
]

# 新的用戶訊息
new_user_msg = "今天我想練習 AI Prompt 設計，有建議嗎？"
previous_messages.append({"role": "user", "content": new_user_msg})

response = llm.invoke(previous_messages)
print("法寶記錄回覆：")
print(response.content)
