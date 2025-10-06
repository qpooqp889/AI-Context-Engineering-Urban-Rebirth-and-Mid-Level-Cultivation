# ---------------------------
# llm_test.py
# ---------------------------
# 修仙比喻：感應天地靈氣，測試內力流動（LLM 基本輸入輸出）
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# ---------------------------
# 1. 載入環境變數
# ---------------------------
load_dotenv()  # 從 .env 載入 API Key

GROQ_API_KEY = os.getenv("GROQ_API_KEY")  # 使用真實 API Key
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://api.groq.com/openai/v1")

# ---------------------------
# 2. 初始化 LLM（法寶啟動）
# ---------------------------
llm = ChatOpenAI(
    model_name=LLM_MODEL,
    openai_api_key=GROQ_API_KEY,
    openai_api_base=OPENAI_API_BASE,
    temperature=0.7
)

# ---------------------------
# 3. 施展第一道法訣（簡單對話測試）
# ---------------------------
prompt = "請用簡單文字描述陳凡如何在都市中修煉 AI 法力。"

# 呼叫 LLM
result = llm.invoke(prompt)
story_text = result.content  # 只取文字內容

print("法寶啟動結果：")
print(story_text)

