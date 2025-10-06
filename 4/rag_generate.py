"""
rag_generate.py
結合 LLM 與檢索結果生成回答
修仙比喻：
吸收法力並直接施展功法，功力精純。RAG 相當於修士先感應靈氣（檢索知識），
再融合內力施展法術（生成回答），避免浪費真氣。

操作示意：
> 查詢: "如何快速提升都市修仙心法"
> LLM 回答:
"要快速提升都市修仙心法，首先掌握 AI Context Engineering 的基礎心法，
並持續練習 Prompt 設計以提升修煉效率。利用向量資料庫快速檢索法術知識，
可在最短時間內吸收精華，功力倍增。"
"""

import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.schema.embeddings import Embeddings
from langchain.prompts import ChatPromptTemplate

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
# 3. 自定義 Embeddings 類別
# ---------------------------
class LLMMockEmbeddings(Embeddings):
    def embed_documents(self, texts):
        vectors = []
        for t in texts:
            prompt = f"Convert the following text into a Python list of 8 float numbers:\n{t}"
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

# ---------------------------
# 4. 載入 Chroma 向量資料庫
# ---------------------------
persist_directory = "./chroma_db"
vector_store = Chroma.from_texts(
    texts=[
        "陳凡學會了 AI Context Engineering 的基礎心法。",
        "都市修仙者利用向量資料庫快速檢索法術知識。",
        "持續練習 Prompt 設計，提升修煉效率。"
    ],
    embedding=embeddings,
    persist_directory=persist_directory,
    collection_name="urban_xiuxian"
)

# ---------------------------
# 5. 查詢與檢索
# ---------------------------
query = "如何快速提升都市修仙心法"
query_vector = embeddings.embed_query(query)
retrieved_docs = vector_store.similarity_search_by_vector(query_vector, k=2)



# 將檢索結果整合成上下文
context_text = "\n".join([doc.page_content for doc in retrieved_docs])

print('context_text',context_text)

# ---------------------------
# 6. 使用 LLM 生成回答
# ---------------------------
prompt = ChatPromptTemplate.from_template(
    "你是一名都市修仙大師，根據以下文獻內容回答問題。\n"
    "文獻內容:\n{context}\n"
    "問題: {question}\n"
    "請用簡明而精準的語言回答。"
)

final_prompt = prompt.format_prompt(context=context_text, question=query)
answer = llm.invoke(final_prompt)

# ---------------------------
# 7. 顯示結果
# ---------------------------
print("=== 問題 ===")
print(query)
print("\n=== LLM 回答 ===")
print(answer.content)
