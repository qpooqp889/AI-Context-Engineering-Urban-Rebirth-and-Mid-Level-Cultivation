"""
多模態文本檢索示範
操作示意：
> 輸入: 查詢 "都市地圖"
> 輸出: 返回最相關文本或圖像描述
修仙比喻：觀察地圖與法寶圖像，感知天地靈氣流向。
"""

from langchain.vectorstores import Chroma
from langchain.schema.embeddings import Embeddings

# ---------------------------
# 模擬 Embeddings
# ---------------------------
class MockEmbeddings(Embeddings):
    def embed_documents(self, texts):
        import random
        return [[random.random() for _ in range(8)] for t in texts]
    def embed_query(self, text):
        import random
        return [random.random() for _ in range(8)]

embeddings = MockEmbeddings()

# ---------------------------
# 建立 Chroma 向量庫
# ---------------------------
texts = [
    "都市地圖描述",
    "法寶圖像特徵",
]
vector_store = Chroma.from_texts(texts=texts, embedding=embeddings, persist_directory="./chroma_multi_modal")

# ---------------------------
# 查詢示範
# ---------------------------
query = "法寶"
query_vector = embeddings.embed_query(query)
results = vector_store.similarity_search_by_vector(query_vector, k=1)

print("=== 查詢結果 ===")
for doc in results:
    print(doc.page_content)
