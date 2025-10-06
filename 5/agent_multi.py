"""
agent_multi.py
多工具 Agent，自動決策
法寶自動感知敵情，運用最佳法術

操作示意：
> 輸入: 發現敵人攻擊
> 輸出: Agent 自動選擇最合適法術
"""

import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOpenAI
from langchain.agents import Tool, initialize_agent, AgentType
import re

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")

llm = ChatOpenAI(model_name=LLM_MODEL, openai_api_key=GROQ_API_KEY, temperature=0)

# ---------------------------
# 定義多個法寶工具
# ---------------------------
def fire_spell(input_str: str):
    return "釋放火焰法術，灼燒敵人！"

def ice_spell(input_str: str):
    return "釋放冰凍法術，減緩敵人行動！"

def heal_spell(input_str: str):
    return "施放治療法術，回復自身或隊友生命！"

def calculate_magic(input_str: str):
    numbers = re.findall(r'\d+', input_str)
    if len(numbers) >= 2:
        return int(numbers[0]) + int(numbers[1])
    return 0

# ---------------------------
# 封裝成 Agent 工具
# ---------------------------
tools = [
    Tool("FireSpell", fire_spell, "火焰法術，攻擊敵人"),
    Tool("IceSpell", ice_spell, "冰凍法術，控制敵人"),
    Tool("HealSpell", heal_spell, "治療法術"),
    Tool("CalculateMagic", calculate_magic, "計算兩個數字，例如 '計算 6 + 10'"),
]

# ---------------------------
# 初始化多工具 Agent
# ---------------------------
agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

# ---------------------------
# Agent 自動決策示範
# ---------------------------
# 1. 敵人攻擊情況
result1 = agent.run("敵人攻擊我，應該使用哪個法術？")
print(result1)

# 2. 需要治療隊友
result2 = agent.run("隊友受傷，立即回復")
print(result2)

# 3. 計算法力消耗
result3 = agent.run("計算 7 + 15")
print(result3)
