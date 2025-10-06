# -*- coding: utf-8 -*-
"""
context_engine_memory_chroma.py
修煉篇：Context Engine + 記憶管理 + Chroma 向量庫
修仙比喻：丹田初成，靈氣運行初步，短期/長期記憶協助功法循環
"""

import os
from langchain_community.vectorstores import Chroma
from langchain.vectorstores import VectorStore
from langchain.schema.embeddings import Embeddings
from langchain.memory import ConversationBufferMemory

# ---------------------------
# 模擬 Embeddings（免 API Key）
# ---------------------------
class DummyEmbeddings(Embeddings):
    def embed_documents(self, texts):
        import random
        return [[random.random() for _ in range(8)] for t in texts]

    def embed_query(self, text):
        import random
        return [random.random() for _ in range(8)]

embeddings = DummyEmbeddings()

# ---------------------------
# 建立 Chroma 向量庫
# ---------------------------
persist_directory = "./chroma_memory"
collection_name = "urban_rebirth"

# 初始文本資料
docs = [
    "陳凡初入都市，學會AI基礎心法",
    "都市修仙者可利用向量資料庫快速檢索法術知識",
    "持續練習Prompt設計提升效率"
]

vectorstore = Chroma.from_texts(
    texts=docs,
    embedding=embeddings,
    persist_directory=persist_directory,
    collection_name=collection_name
)

# ---------------------------
# 記憶管理（短期 + 長期）
# ---------------------------
short_term_memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
long_term_memory = ConversationBufferMemory(memory_key="long_term", return_messages=True)

# ---------------------------
# 查詢 + 記憶更新函式
# ---------------------------
def query_context_engine(query: str):
    # 1. 向量檢索
    results = vectorstore.similarity_search(query, k=2)
    retrieved_texts = [r.page_content for r in results]

    # 2. 短期記憶更新
    short_term_memory.save_context({"input": query}, {"output": retrieved_texts})

    # 3. 長期記憶更新（累積摘要）
    summary_text = " | ".join(retrieved_texts)
    long_term_memory.save_context({"input": query}, {"output": summary_text})

    # 4. 輸出示意
    output = {
        "query": query,
        "retrieved_texts": retrieved_texts,
        "short_term_memory": short_term_memory.buffer,
        "long_term_memory": long_term_memory.buffer
    }
    return output

# ---------------------------
# 練功示範
# ---------------------------
if __name__ == "__main__":
    queries = [
        "AI Context Engineering 修煉法",
        "Prompt 設計提升效率",
        "都市修仙秘法"
    ]

    for q in queries:
        result = query_context_engine(q)
        print("===== 查詢 =====")
        print(f"問題: {result['query']}")
        print(f"檢索結果: {result['retrieved_texts']}")
        print(f"短期記憶: {result['short_term_memory'][-1]}")
        print(f"長期記憶: {result['long_term_memory'][-1]}")
        print("\n")
