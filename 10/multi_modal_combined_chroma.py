"""
文本+圖像+數據綜合檢索
操作示意：
> 輸入: "火焰法寶"
> 輸出: 返回最相關的文本、圖像或數據
修仙比喻：法寶靈氣與天地元素融合，提升戰力感知。
"""

from langchain.vectorstores import Chroma
from langchain.schema.embeddings import Embeddings

class MockEmbeddings(Embeddings):
    def embed_documents(self, texts):
        import random
        return [[random.random() for _ in range(8)] for t in texts]
    def embed_query(self, text):
        import random
        return [random.random() for _ in range(8)]

embeddings = MockEmbeddings()

combined_texts = [
    "都市地圖描述",
    "火焰法寶圖描述",
    "火焰劍 攻擊力 120"
]

vector_store = Chroma.from_texts(combined_texts, embedding=embeddings, persist_directory="./chroma_combined")

query = "火焰法寶"
query_vector = embeddings.embed_query(query)
results = vector_store.similarity_search_by_vector(query_vector, k=2)

print("=== 查詢結果 ===")
for doc in results:
    print(doc.page_content)
