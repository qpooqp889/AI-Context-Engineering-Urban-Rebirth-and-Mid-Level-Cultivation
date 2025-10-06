# ---------------------------
# context_query.py
# ---------------------------
# 修仙比喻：善用丹田靈氣，瞬間找到最適合的功法層次

"""
🔮 修仙比喻：

query → 丹田運氣：發出查詢，像法師感應丹田靈氣。

vector_store.similarity_search_by_vector → 功法層次檢索：快速找到最契合當前法力層次的功法。

results → 精準吸收法力：只吸收最有用的精華，避免功力溢出。
"""
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain.schema.embeddings import Embeddings
from langchain.schema import Document

# ---------------------------
# 1. 載入環境變數
# ---------------------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# ---------------------------
# 2. 初始化 LLM
# ---------------------------
llm = ChatOpenAI(
    model_name="llama-3.1-8b-instant",
    openai_api_key=GROQ_API_KEY,
    temperature=0
)

# ---------------------------
# 3. 假設已有向量資料庫（法寶靈氣存儲窟）
#    這裡直接示範簡單 chunks
# ---------------------------
chunks = [
    "陳凡學會了AI Context Engineering的基礎心法。",
    "都市修仙者可以利用向量資料庫快速檢索法術知識。",
    "持續練習Prompt設計，提升修煉效率。"
]
documents = [Document(page_content=text) for text in chunks]

# ---------------------------
# 4. 將文字轉向量的函數（注入靈氣到法寶）
# ---------------------------
def text_to_vector(text):
    prompt = f"Convert the following text into a Python list of 8 float numbers:\n{text}"
    result = llm.invoke(prompt)
    try:
        vector = eval(result.content.strip())
        if not isinstance(vector, list) or len(vector) != 8:
            raise ValueError
        return vector
    except:
        import random
        return [random.random() for _ in range(8)]

# ---------------------------
# 5. 自定義 Embeddings 類別
# ---------------------------
class LLMMockEmbeddings(Embeddings):
    def embed_documents(self, texts):
        return [text_to_vector(t) for t in texts]
    def embed_query(self, text):
        return text_to_vector(text)

embeddings = LLMMockEmbeddings()

# ---------------------------
# 6. 建立 FAISS 向量資料庫
# ---------------------------
vector_store = FAISS.from_documents(documents, embeddings)

# ---------------------------
# 7. 查詢向量資料庫（感知丹田靈氣）
# ---------------------------
query = "如何練習AI心法"
query_vector = embeddings.embed_query(query)
results = vector_store.similarity_search_by_vector(query_vector, k=2)  # 找最相關的兩段功法

# ---------------------------
# 8. 顯示檢索結果（施法感知）
# ---------------------------
print("---- 丹田靈氣檢索結果 ----")
for i, r in enumerate(results, 1):
    print(f"[第{i}層功法] {r.page_content}")
