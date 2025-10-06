"""
memory_buffer.py
使用 ConversationBufferMemory 保存短期對話上下文
修仙比喻：丹田靈氣循環，隨時可取
操作示意：
> 玩家: 今天修煉什麼法術？
> AI: 建議練習心法感知術
> 玩家: 再給我提示
> AI: 心法感知術效果加成 5%
"""

import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain.prompts import ChatPromptTemplate

# ---------------------------
# 1. 載入環境變數
# ---------------------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")

# ---------------------------
# 2. 初始化 LLM
# ---------------------------
llm = ChatOpenAI(model_name=LLM_MODEL, openai_api_key=GROQ_API_KEY, temperature=0)

# ---------------------------
# 3. 設定短期記憶
# ---------------------------
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

# ---------------------------
# 4. 範例對話
# ---------------------------
def chat_with_memory(user_input):
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", "你是都市修仙 AI 助手，回答應用修煉問題。"),
        ("user", "{input}")
    ])
    formatted_prompt = prompt_template.format_messages(input=user_input)
    response = llm.invoke(formatted_prompt)
    memory.chat_memory.add_user_message(user_input)
    memory.chat_memory.add_ai_message(response.content)
    return response.content

# ---------------------------
# 5. 示範練功
# ---------------------------
print("=== 短期記憶練功示範 ===")
print(chat_with_memory("今天修煉什麼法術？"))
print(chat_with_memory("再給我提示"))
