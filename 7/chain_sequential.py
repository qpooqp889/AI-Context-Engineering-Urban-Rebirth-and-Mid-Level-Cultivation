from langchain.chat_models import ChatOpenAI
from langchain.chains import LLMChain, SequentialChain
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
# 建立三步 LLMChain，每個指定不同的 output_key
# ---------------------------
chain1 = LLMChain(
    llm=llm,
    prompt=ChatPromptTemplate.from_template("生成今日心法修煉步驟"),
    output_key="心法"
)

chain2 = LLMChain(
    llm=llm,
    prompt=ChatPromptTemplate.from_template("生成今日靈力提升步驟"),
    output_key="靈力"
)

chain3 = LLMChain(
    llm=llm,
    prompt=ChatPromptTemplate.from_template("生成今日法寶精煉步驟"),
    output_key="法寶"
)

# ---------------------------
# 使用 SequentialChain
# ---------------------------
seq_chain = SequentialChain(
    chains=[chain1, chain2, chain3],
    input_variables=[],  # 無需外部輸入
    output_variables=["心法","靈力","法寶"]
)

result = seq_chain({})
print("=== 今日完整修煉流程 ===")
print("心法:", result["心法"])
print("靈力:", result["靈力"])
print("法寶:", result["法寶"])
