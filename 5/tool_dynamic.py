"""
tool_dynamic.py
動態生成 Prompt / 計算
修士運轉真氣，法力可變化

操作示意：
> 輸入: 動態生成計算 7 + 12
> 輸出: 19
"""

import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOpenAI

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")

llm = ChatOpenAI(model_name=LLM_MODEL, openai_api_key=GROQ_API_KEY, temperature=0)

# 動態生成計算 Prompt
def dynamic_calculate(a: int, b: int):
    prompt = f"計算法力 {a} + {b}，請輸出結果"
    response = llm.invoke(prompt)
    print(response.content)

dynamic_calculate(7,12)
