"""
memory_dynamic.py
動態更新對話上下文
修仙比喻：法寶隨戰況自動調整法力
操作示意：
> 玩家: 我進入火焰秘境
> AI: 自動切換防火法術
"""

import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain.prompts import ChatPromptTemplate

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")

llm = ChatOpenAI(model_name=LLM_MODEL, openai_api_key=GROQ_API_KEY, temperature=0)

memory = ConversationBufferMemory(memory_key="dynamic_context", return_messages=True)

def chat_dynamic(user_input):
    # 每次動態更新上下文
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", "你是都市修仙 AI 助手，隨時更新對話上下文，調整法力運行。"),
        ("user", "{input}")
    ])
    formatted_prompt = prompt_template.format_messages(input=user_input)
    response = llm.invoke(formatted_prompt)
    memory.chat_memory.add_user_message(user_input)
    memory.chat_memory.add_ai_message(response.content)
    return response.content

print("=== 動態上下文練功示範 ===")
print(chat_dynamic("我進入火焰秘境"))
print(chat_dynamic("需要提升防火法術"))
