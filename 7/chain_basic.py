"""
chain_basic.py
單步 LLMChain，生成簡單修煉計畫
修仙比喻：初練心法，每日按步打坐，累積內力

操作示意：
> 輸入：今天修煉計畫
> 輸出：生成今日心法步驟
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
# 建立單步 LLMChain
# ---------------------------
prompt = ChatPromptTemplate.from_template(
    "生成今日都市修仙修煉計畫，簡單列出步驟。"
)

chain = LLMChain(llm=llm, prompt=prompt)

# ---------------------------
# 執行練功
# ---------------------------
result = chain.run({})
print("=== 今日修煉計畫 ===")
print(result)
