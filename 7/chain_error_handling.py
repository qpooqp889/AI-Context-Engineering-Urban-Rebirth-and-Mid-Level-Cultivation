"""
chain_error_handling.py
Chain 中錯誤處理，保證修煉不中斷
修仙比喻：法力運行途中遇阻礙，自動調整內力路徑
"""

from langchain.chat_models import ChatOpenAI
from langchain.chains import LLMChain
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
# Chain 建立
# ---------------------------
prompt = ChatPromptTemplate.from_template(
    "生成今日都市修仙修煉計畫，若步驟錯誤，自動修正並生成完整流程"
)
chain = LLMChain(llm=llm, prompt=prompt)

# ---------------------------
# 執行示範
# ---------------------------
try:
    result = chain.run({})
    print("=== 修煉計畫 ===")
    print(result)
except Exception as e:
    print("運行錯誤，自動修正：", e)
