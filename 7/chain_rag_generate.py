"""
chain_rag_generate.py
結合 RAG 與 Chain，自動生成個性化修煉計畫
修仙比喻：先吸靈氣，再按步精煉法寶，功力倍增

操作示意：
> 輸入：玩家屬性設定
> 輸出：個性化修煉計畫
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from langchain.prompts import ChatPromptTemplate
from langchain.vectorstores import FAISS
from langchain.schema.embeddings import Embeddings

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL","llama-3.1-8b-instant")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE","https://api.groq.com/openai/v1")

llm = ChatOpenAI(
    model_name=LLM_MODEL,
    openai_api_key=GROQ_API_KEY,
    temperature=0,
    openai_api_base=OPENAI_API_BASE
)

# ---------------------------
# 模擬文本資料庫
# ---------------------------
texts = [
    "陳凡學會AI基礎心法",
    "都市修仙者可利用向量資料庫快速檢索法術知識",
    "持續練習Prompt設計提升效率"
]

# ---------------------------
# 真實向量生成
# ---------------------------
class LLMMockEmbeddings(Embeddings):
    def embed_documents(self, texts):
        vectors = []
        for t in texts:
            prompt = f"將以下文本轉換為 8 維向量（Python list of float numbers）：{t}"
            result = llm.invoke(prompt)
            try:
                vec = eval(result.content.strip())
                if not isinstance(vec, list) or len(vec) != 8:
                    raise ValueError
                vectors.append(vec)
            except:
                import random
                vectors.append([random.random() for _ in range(8)])
        return vectors

    def embed_query(self, text):
        return self.embed_documents([text])[0]

embeddings = LLMMockEmbeddings()
vector_store = FAISS.from_texts(texts, embeddings)

# ---------------------------
# 查詢 + LLMChain 生成
# ---------------------------
prompt = ChatPromptTemplate.from_template(
    "根據以下檢索到的法術知識，生成個性化都市修仙修煉計畫：{context}"
)
chain = LLMChain(llm=llm, prompt=prompt)

# 查詢向量資料庫
query = "玩家屬性: 力量強, 靈氣足"
query_vector = embeddings.embed_query(query)
docs = vector_store.similarity_search_by_vector(query_vector, k=3)

# 將檢索結果合併為 context
context_text = "\n".join([doc.page_content for doc in docs])

# 生成個性化修煉計畫
result = chain.run({"context": context_text})
print("=== 個性化修煉計畫 ===")
print(result)
