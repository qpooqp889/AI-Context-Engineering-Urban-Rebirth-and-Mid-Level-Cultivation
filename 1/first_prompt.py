# ---------------------------
# first_prompt.py
# ---------------------------
# 修仙比喻：鍛煉初級法寶運用，提升感知能力（Prompt 基礎）
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# ---------------------------
# 1. 載入環境變數
# ---------------------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")  # 真實 API Key

# ---------------------------
# 2. 初始化 LLM
# ---------------------------
llm = ChatOpenAI(
    model_name="llama-3.1-8b-instant",
    openai_api_key=GROQ_API_KEY,
    temperature=0
)

# ---------------------------
# 3. 設計簡單 Prompt（初級法寶練習）
# ---------------------------
# 修仙比喻：這相當於第一次激活法寶靈光，感知天地法則
prompt = """
你是一位都市修仙者的法寶指導老師。
請用簡單易懂的語言，解釋什麼是「AI Context Engineering」，並舉一個生活中簡單的例子。
"""

# ---------------------------
# 4. 呼叫 LLM 並獲取回覆
# ---------------------------
response = llm.invoke(prompt)

# ---------------------------
# 5. 顯示結果
# ---------------------------
print("初級法寶感知結果：")
print(response.content)
