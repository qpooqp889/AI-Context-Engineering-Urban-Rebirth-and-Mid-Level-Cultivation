"""
多模態圖像檢索示範
操作示意：
> 輸入: "火焰法寶圖"
> 輸出: 返回相似圖像描述
修仙比喻：以靈眼觀察法寶紋路，提升丹田感知。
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

images = [
    "火焰法寶圖描述",
    "水晶法寶圖描述",
    "靈獸圖像"
]

vector_store = Chroma.from_texts(images, embedding=embeddings, persist_directory="./chroma_images")

query = "火焰法寶圖"
query_vector = embeddings.embed_query(query)
results = vector_store.similarity_search_by_vector(query_vector, k=2)

print("=== 查詢結果 ===")
for doc in results:
    print(doc.page_content)
