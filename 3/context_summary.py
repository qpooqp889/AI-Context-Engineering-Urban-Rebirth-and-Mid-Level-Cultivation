# ---------------------------
# context_summary.py
# ---------------------------
# 修仙比喻：提煉每層丹田的功法精華，只吸收有用法力
import os
from dotenv import load_dotenv
from langchain.schema import Document
from langchain_openai import ChatOpenAI

# ---------------------------
# 1. 載入環境變數
# ---------------------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# ---------------------------
# 2. 假設已有分段 Document（丹田靈氣）
# ---------------------------
documents = [
    Document(page_content="陳凡學會了AI Context Engineering的基礎心法。"),
    Document(page_content="都市修仙者可以利用向量資料庫快速檢索法術知識。"),
    Document(page_content="持續練習Prompt設計，提升修煉效率。")
]

# ---------------------------
# 3. 初始化 LLM（法寶感知力）
# ---------------------------
llm = ChatOpenAI(
    model="llama-3.1-8b-instant",
    temperature=0.2,
    openai_api_key=GROQ_API_KEY,
    openai_api_base="https://api.groq.com/openai/v1"
)

# ---------------------------
# 4. 對每段文字生成摘要（提煉功法精華）
# ---------------------------
summaries = []
for i, doc in enumerate(documents):
    prompt = f"請將以下修仙功法精華提煉成一句話：\n{doc.page_content}"
    result = llm.invoke(prompt)
    summaries.append(result.content)  # 保存精華

# ---------------------------
# 5. 顯示每段摘要（體驗提煉後的法力）
# ---------------------------
print("---- 丹田功法精華摘要 ----")
for i, summary in enumerate(summaries):
    print(f"[丹田層{i+1}] {summary}")

