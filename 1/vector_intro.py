# ---------------------------
# vector_intro.py
# ---------------------------
# 修仙比喻：打造靈氣存儲窟，便於隨時取用（向量資料庫操作）
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain.schema.embeddings import Embeddings  # ✅ 改成官方 schema

# ---------------------------
# 1. 載入環境變數
# ---------------------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")  # 真實 API Key

# ---------------------------
# 2. 初始化 LLM
# ---------------------------
llm = ChatOpenAI(
    model_name="llama-3.1-8b-instant",
    openai_api_key=GROQ_API_KEY,
    temperature=0
)

# ---------------------------
# 3. 準備文本資料（靈氣存放）
# ---------------------------
texts = [
    "陳凡學會了AI Context Engineering的基礎心法。",
    "都市修仙者可以利用向量資料庫快速檢索法術知識。",
    "持續練習Prompt設計，提升修煉效率。"
]

# ---------------------------
# 4. 將文字轉向量的函數（注入靈氣到法寶）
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
# 6. 建立 FAISS 向量資料庫
# ---------------------------
vector_store = FAISS.from_texts(texts, embeddings)

# ---------------------------
# 7. 搜尋資料（取用靈氣）
# ---------------------------
query = "如何練習AI心法"
results = vector_store.similarity_search(query, k=1)

# ---------------------------
# 8. 顯示檢索結果
# ---------------------------
print("靈氣檢索結果：")
print(results[0].page_content)
