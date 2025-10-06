"""
chroma_store.py
建立 Chroma 向量資料庫，跨平台存儲
跨法寶存儲靈氣，長期修煉

修仙比喻：
法寶靈窟建成後，修士可將吸收到的靈氣按層次存入，日後修煉或施法時
可快速取用，不必每次重新吸納。這裡向量資料庫就像法寶靈窟，每段文本
都是一股靈氣，向量是其內在功力數值化，Chroma 負責長期穩定存放。

操作結果示意：
> 查詢: 如何快速提升修煉效率
> 檢索到的法力層次：
1. 持續練習 Prompt 設計，提升修煉效率。
2. 都市修仙者利用向量資料庫快速檢索法術知識。
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.vectorstores import Chroma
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
# 3. 準備文本資料（靈氣存放）
# ---------------------------
texts = [
    "陳凡學會了 AI Context Engineering 的基礎心法。",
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
# 6. 建立 Chroma 向量資料庫
# ---------------------------
persist_directory = "chroma_db"  # Chroma 存儲目錄
vector_store = Chroma.from_texts(
    texts=texts,
    embedding=embeddings,
    persist_directory=persist_directory
)
vector_store.persist()  # 將向量存到本地 / 跨平台可載入

# ---------------------------
# 7. 查詢示範
# ---------------------------
query = "如何快速提升修煉效率"
query_vector = embeddings.embed_query(query)
results = vector_store.similarity_search_by_vector(query_vector, k=2)

# ---------------------------
# 8. 顯示結果
# ---------------------------
print("查詢:", query)
print("檢索到的法力層次：")
for idx, doc in enumerate(results, 1):
    print(f"{idx}. {doc.page_content}")
