"""
tool_api.py
結合外部 API（如搜索）
呼喚天材地寶，瞬間吸收靈氣

操作示意：
> 輸入: 查詢 AI Context Engineering
> 輸出: 摘要或相關法術知識
"""

import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOpenAI
from langchain.agents import Tool, initialize_agent, AgentType

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")

llm = ChatOpenAI(model_name=LLM_MODEL, openai_api_key=GROQ_API_KEY, temperature=0)

# 模擬 API 工具
def search_magic(query: str):
    return f"檢索到的法術知識摘要: {query}"

search_tool = Tool("SearchMagic", search_magic, "檢索法術知識")

agent = initialize_agent([search_tool], llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True)
result = agent.run("查詢 AI Context Engineering")
print(result)
