"""
範例 4-1：RAG 基礎流程示範（模擬向量）
功能：檢索增強生成（Retrieval-Augmented Generation）
修仙比喻：丹田感應靈氣，找到功法精華
"""

import random

# ---------------------------
# 1. 模擬文本資料（注入靈氣）
# ---------------------------
texts = [
    "AI Context Engineering 基礎心法：掌握向量思維",
    "Prompt 設計技巧：如同運功步法，需要精準控制",
    "上下文管理秘笈：善用歷史訊息提高修煉效率"
]

# ---------------------------
# 2. 模擬向量生成（每段文字對應一個 8 維向量）
# ---------------------------
def text_to_vector(text):
    # 模擬向量，隨機生成 8 個 float
    return [random.random() for _ in range(8)]

vectors = [text_to_vector(t) for t in texts]

# ---------------------------
# 3. 模擬向量資料庫（FAISS 風格）
# ---------------------------
class MockVectorStore:
    def __init__(self, texts, vectors):
        self.texts = texts
        self.vectors = vectors
    
    def similarity_search_by_vector(self, query_vector, k=1):
        # 用簡單歐氏距離找最接近的向量
        def distance(v1, v2):
            return sum((a-b)**2 for a,b in zip(v1,v2))**0.5
        dists = [distance(query_vector, v) for v in self.vectors]
        indices = sorted(range(len(dists)), key=lambda i: dists[i])[:k]
        return [self.texts[i] for i in indices]

vector_store = MockVectorStore(texts, vectors)

# ---------------------------
# 4. 查詢資料庫
# ---------------------------
query = "如何練習AI心法"
query_vector = text_to_vector(query)  # 模擬查詢向量
results = vector_store.similarity_search_by_vector(query_vector, k=1)
context = results[0]

# ---------------------------
# 5. 模擬 LLM 回答
# ---------------------------
def mock_llm(prompt):
    # 模擬 LLM 回答
    return f"根據檢索到的功法精華：'{context}'，建議每日練習 30 分鐘，逐步提升修為。"

answer = mock_llm(context)

print("查詢:", query)
print("檢索到的功法:", context)
print("模擬 LLM 回答:", answer)
