# ---------------------------
# chat_prompt_template.py
# ---------------------------
# 修仙比喻：為都市修仙 AI 助手布置初級法陣
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts.chat import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate

# 1. 載入環境變數
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# 2. 初始化 LLM
llm = ChatOpenAI(model_name="llama-3.1-8b-instant", openai_api_key=GROQ_API_KEY, temperature=0)

# 3. 設計 ChatPromptTemplate
system_msg = SystemMessagePromptTemplate.from_template(
    "你是都市修仙者的法寶指導老師，回答問題時保持簡單易懂。"
)
human_msg = HumanMessagePromptTemplate.from_template("{question}")

prompt = ChatPromptTemplate.from_messages([system_msg, human_msg])

# 4. 測試對話
question = "什麼是 AI Context Engineering？"
messages = prompt.format_messages(question=question)
response = llm.invoke(messages)

print("法寶啟動回覆：")
print(response.content)
