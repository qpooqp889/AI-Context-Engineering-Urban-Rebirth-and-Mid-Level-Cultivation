"""
tool_basic.py
單一工具呼叫示範
法寶初成，可釋放基本法術

操作示意：
> 查詢: 計算法力 3 + 5
> 輸出: 8
"""

import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOpenAI

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")

llm = ChatOpenAI(
    model_name=LLM_MODEL,
    openai_api_key=GROQ_API_KEY,
    temperature=0
)

# 單工具示範：計算法力
def calculate_magic(a: int, b: int) -> int:
    return a + b

result = calculate_magic(3,5)
print("計算結果:", result)
