"""
RAG + 多模態檢索示範
操作示意：
> 輸入: 查詢 "火焰法寶使用技巧"
> 輸出: 返回最相關資訊組合成回答
修仙比喻：先吸天地靈氣，再將法寶能量融合，功力倍增。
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

rag_texts = [
    "火焰法寶使用於戰鬥場景",
    "火焰法寶需要靈力支援",
    "都市修仙者可通過任務獲得火焰法寶"
]

vector_store = Chroma.from_texts(rag_texts, embedding=embeddings, persist_directory="./chroma_rag")

query = "火焰法寶使用技巧"
query_vector = embeddings.embed_query(query)
results = vector_store.similarity_search_by_vector(query_vector, k=2)

# 模擬 RAG 組合回答
answer = "綜合檢索結果：\n" + "\n".join([doc.page_content for doc in results])
print(answer)
