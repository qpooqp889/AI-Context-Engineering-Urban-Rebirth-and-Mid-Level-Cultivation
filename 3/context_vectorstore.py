# ---------------------------
# context_vectorstore.py
# ---------------------------
# 修仙比喻：打造靈氣存儲窟，將分段文本注入法寶，隨時取用法術
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain.schema.embeddings import Embeddings
from langchain.schema import Document

# ---------------------------
# 1. 載入環境變數
# ---------------------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# ---------------------------
# 2. 初始化 LLM
# ---------------------------
llm = ChatOpenAI(
    model_name="llama-3.1-8b-instant",
    openai_api_key=GROQ_API_KEY,
    temperature=0
)

# ---------------------------
# 3. 假設已有長文本分段（chunk），每段為一塊靈氣
# ---------------------------
chunks = [
    "陳凡學會了AI Context Engineering的基礎心法。",
    "都市修仙者可以利用向量資料庫快速檢索法術知識。",
    "持續練習Prompt設計，提升修煉效率。"
]

# 封裝成 Document
documents = [Document(page_content=text) for text in chunks]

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
# 6. 建立 FAISS 向量資料庫（法寶靈氣存儲窟）
# ---------------------------
vector_store = FAISS.from_documents(documents, embeddings)

# ---------------------------
# 7. 搜尋資料（取用靈氣）
# ---------------------------
query = "如何練習AI心法"
results = vector_store.similarity_search(query, k=1)

# ---------------------------
# 8. 顯示檢索結果（施法感知）
# ---------------------------
print("---- 靈氣檢索結果 ----")
print(results[0].page_content)
