"""
vector_query.py
查詢 Chroma 向量資料庫，進行相似度檢索
修仙比喻：丹田靈氣運轉，精準找到功法層次
操作示意：
輸入查詢：'如何快速練習都市修仙心法'
輸出可能：
[1] 陳凡學會AI基礎心法
[2] 都市修仙者利用向量資料庫檢索法術
"""

import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOpenAI
from langchain_community.vectorstores import Chroma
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
# 3. 自定義 Embeddings 類別
# ---------------------------
class LLMMockEmbeddings(Embeddings):
    def embed_documents(self, texts):
        vectors = []
        for t in texts:
            prompt = f"Convert the following text into a Python list of 8 float numbers:\n{t}"
            result = llm.invoke(prompt)
            try:
                vec = eval(result.content.strip())
                if not isinstance(vec, list) or len(vec) != 8:
                    raise ValueError
                vectors.append(vec)
            except:
                import random
                vectors.append([random.random() for _ in range(8)])
        return vectors

    def embed_query(self, text):
        return self.embed_documents([text])[0]

embeddings = LLMMockEmbeddings()

# ---------------------------
# 4. 載入或建立 Chroma 向量資料庫
# ---------------------------
persist_directory = "./chroma_db"
texts = [
    "陳凡學會了 AI Context Engineering 的基礎心法。",
    "都市修仙者利用向量資料庫快速檢索法術知識。",
    "持續練習 Prompt 設計，提升修煉效率。"
]

# 如果資料庫已存在，直接載入；否則用 from_texts 建立
vector_store = Chroma.from_texts(
    texts=texts,
    embedding=embeddings,
    persist_directory=persist_directory,
    collection_name="urban_xiuxian"
)

# ---------------------------
# 5. 查詢資料庫
# ---------------------------
query = "如何快速練習都市修仙心法"
query_vector = embeddings.embed_query(query)
results = vector_store.similarity_search_by_vector(query_vector, k=2)

# ---------------------------
# 6. 顯示檢索結果
# ---------------------------
print("=== 查詢結果 ===")
for i, doc in enumerate(results, 1):
    print(f"[{i}] {doc.page_content}")
