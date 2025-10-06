"""
memory_player.py
記住玩家設定與偏好
修仙比喻：法寶記住主人特質，自動運功
操作示意：
> 玩家: 我擅長水系法術
> AI: 已記住，水系法術效果提升
"""

import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOpenAI
from langchain.memory import ConversationSummaryMemory
from langchain.prompts import ChatPromptTemplate

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")

llm = ChatOpenAI(model_name=LLM_MODEL, openai_api_key=GROQ_API_KEY, temperature=0)

memory = ConversationSummaryMemory(llm=llm, memory_key="player_profile", return_messages=True)

def chat_player(user_input):
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", "你是都市修仙 AI 助手，記住玩家設定，提供個性化建議。"),
        ("user", "{input}")
    ])
    formatted_prompt = prompt_template.format_messages(input=user_input)
    response = llm.invoke(formatted_prompt)
    memory.chat_memory.add_user_message(user_input)
    memory.chat_memory.add_ai_message(response.content)
    return response.content

print("=== 玩家偏好記憶示範 ===")
print(chat_player("我擅長水系法術"))
print(chat_player("推薦水系修煉方案"))
