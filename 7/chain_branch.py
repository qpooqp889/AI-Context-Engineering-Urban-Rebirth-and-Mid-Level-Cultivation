"""
chain_branch.py
分支邏輯 Chain，根據條件選擇修煉路線
修仙比喻：遇火焰秘境走防火法術，遇冰霜秘境走水系法術

操作示意：
> 輸入：當前修煉秘境類型
> 輸出：選擇合適法術與修煉步驟
"""

from langchain.chat_models import ChatOpenAI
from langchain.chains import LLMChain, SimpleSequentialChain
from langchain.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL","llama-3.1-8b-instant")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE","https://api.groq.com/openai/v1")

llm = ChatOpenAI(
    model_name=LLM_MODEL,
    openai_api_key=GROQ_API_KEY,
    temperature=0,
    openai_api_base=OPENAI_API_BASE
)

# ---------------------------
# 分支提示模板
# ---------------------------
def select_path(secret_type: str):
    if "火焰" in secret_type:
        prompt = "生成防火法術修煉計畫"
    elif "冰霜" in secret_type:
        prompt = "生成水系法術修煉計畫"
    else:
        prompt = "生成通用法術修煉計畫"
    chain = LLMChain(llm=llm, prompt=ChatPromptTemplate.from_template(prompt))
    return chain.run({})

# ---------------------------
# 執行示範
# ---------------------------
current_secret = "火焰秘境"
result = select_path(current_secret)
print(f"=== {current_secret} 修煉路線 ===")
print(result)
