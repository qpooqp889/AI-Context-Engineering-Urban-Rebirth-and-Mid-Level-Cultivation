# ---------------------------
# context_demo.py
# ---------------------------
# 修仙比喻：小法訣練習，打好心法基礎（上下文對話初步設計）
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate

# ---------------------------
# 1. 載入環境變數
# ---------------------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")  # 真實 API Key
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://api.groq.com/openai/v1")

# ---------------------------
# 2. 初始化 LLM（法寶啟動）
# ---------------------------
chat = ChatOpenAI(
    model_name=LLM_MODEL,
    openai_api_key=GROQ_API_KEY,
    openai_api_base=OPENAI_API_BASE,
    temperature=0.7
)

# ---------------------------
# 3. 設計簡單上下文對話
# ---------------------------
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "你是一位都市修仙者的AI助手。"),
    ("user", "今天我要修煉法力，有什麼建議？"),
    ("user", "我想在城市裡練習AI心法，如何安排？")
])

# 施展小法訣
result = chat.invoke(prompt_template.format_messages({}))

# ---------------------------
# 4. 取得法力回響
# ---------------------------
story_text = result.content  # 只取文字內容

print("法訣施展結果：")
print(story_text)
