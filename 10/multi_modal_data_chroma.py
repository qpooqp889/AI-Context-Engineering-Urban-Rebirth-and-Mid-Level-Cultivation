"""
數據檢索示範
操作示意：
> 輸入: 查詢 "法寶攻擊力"
> 輸出: 返回相關數據描述
修仙比喻：分析法寶屬性數據，調整內力運行。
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

data_texts = [
    "火焰劍 攻擊力 120",
    "冰晶盾 防禦力 80",
    "靈力丹 增加靈力 50"
]

vector_store = Chroma.from_texts(data_texts, embedding=embeddings, persist_directory="./chroma_data")

query = "法寶攻擊力"
query_vector = embeddings.embed_query(query)
results = vector_store.similarity_search_by_vector(query_vector, k=2)

print("=== 查詢結果 ===")
for doc in results:
    print(doc.page_content)
