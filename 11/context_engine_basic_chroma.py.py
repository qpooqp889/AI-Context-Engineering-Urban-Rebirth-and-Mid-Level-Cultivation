# -*- coding: utf-8 -*-
"""
context_engine_basic_chroma.py
功能：單 Agent + 單向量檢索，建立基礎 Context Engine
修仙比喻：丹田初成，靈氣運行初步

操作示意：
> 輸入: 玩家查詢「法寶屬性」
> 輸出: 向量檢索結果 ['火焰劍', '冰霜盾']
"""

from langchain.vectorstores import Chroma
from langchain.schema.embeddings import Embeddings

# ---------------------------
# 模擬 Embeddings，免 API Key
# ---------------------------
class LocalEmbeddings(Embeddings):
    def embed_documents(self, texts):
        import random
        return [[random.random() for _ in range(8)] for t in texts]
    def embed_query(self, text):
        import random
        return [random.random() for _ in range(8)]

# ---------------------------
# 建立 Chroma 向量庫
# ---------------------------
items = ["火焰劍", "冰霜盾", "雷霆斧"]
embeddings = LocalEmbeddings()
db = Chroma.from_texts(items, embeddings)

# ---------------------------
# 單向量檢索
# ---------------------------
query = "查詢法寶屬性"
results = db.similarity_search(query, k=2)
print("檢索結果:", [r.page_content for r in results])
