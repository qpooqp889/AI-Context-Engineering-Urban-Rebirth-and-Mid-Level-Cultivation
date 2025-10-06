"""
memory_summary.py
使用 ConversationSummaryMemory 保存長期對話精華
修仙比喻：精煉靈氣，只吸取核心法力
操作示意：
> 玩家: 我喜歡冰系法術
> AI: 已記住偏好，冰系法術效果提升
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

# ---------------------------
# 設定長期摘要記憶
# ---------------------------
memory = ConversationSummaryMemory(llm=llm, memory_key="long_term", return_messages=True)

def chat_with_summary(user_input):
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", "你是都市修仙 AI 助手，回答修煉問題，並記住玩家偏好。"),
        ("user", "{input}")
    ])
    formatted_prompt = prompt_template.format_messages(input=user_input)
    response = llm.invoke(formatted_prompt)
    memory.chat_memory.add_user_message(user_input)
    memory.chat_memory.add_ai_message(response.content)
    return response.content

print("=== 長期摘要記憶示範 ===")
print(chat_with_summary("我喜歡冰系法術"))
print(chat_with_summary("推薦修煉方案"))
