"""
範例：FAISS 向量資料庫 + LLM 真實向量生成
載入環境變數方式
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain.schema.embeddings import Embeddings

# ---------------------------
# 1. 載入環境變數
# ---------------------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://api.groq.com/openai/v1")
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")

# ---------------------------
# 2. 初始化 LLM
# ---------------------------
llm = ChatOpenAI(
    model_name=LLM_MODEL,
    openai_api_key=GROQ_API_KEY,
    openai_api_base=OPENAI_API_BASE,
    temperature=0
)

# ---------------------------
# 3. 準備文本資料
# ---------------------------
texts = [
    "陳凡掌握了 AI Context Engineering 的基礎心法。",
    "都市修仙者利用向量資料庫快速檢索法術知識。",
    "持續練習 Prompt 設計，提升修煉效率。"
]

# ---------------------------
# 4. 將文本轉向量函數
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
vector_store = FAISS.from_texts(texts, embeddings)

# ---------------------------
# 7. 搜尋資料（取用靈氣）
# ---------------------------
query = "如何提升修煉效率"
query_vector = embeddings.embed_query(query)
results = vector_store.similarity_search_by_vector(query_vector, k=2)

# ---------------------------
# 8. 顯示檢索結果
# ---------------------------
print("查詢:", query)
print("檢索到的法力層次：")
for idx, doc in enumerate(results, 1):
    print(f"{idx}. {doc.page_content}")
