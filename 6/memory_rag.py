"""
memory_rag.py
結合 RAG + 記憶生成回答
修仙比喻：先吸靈氣，再精煉法寶，功力倍增
操作示意：
> 玩家: 如何提升都市修仙效率
> AI: 建議先練心法感知術，再結合法寶靈窟查找資料
"""

import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOpenAI
from langchain.vectorstores import Chroma
from langchain.schema.embeddings import Embeddings
from langchain.memory import ConversationSummaryMemory

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")

llm = ChatOpenAI(model_name=LLM_MODEL, openai_api_key=GROQ_API_KEY, temperature=0)

# ---------------------------
# RAG 向量庫
# ---------------------------
texts = [
    "都市修仙者要持續練習心法感知術。",
    "向量資料庫可快速檢索法術知識。",
    "結合法寶使用可提高功力效率。"
]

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
vector_store = Chroma.from_texts(texts=texts, embedding=embeddings, persist_directory="chroma_rag_db")

memory = ConversationSummaryMemory(llm=llm, memory_key="rag_memory", return_messages=True)

def chat_rag(user_input):
    query_vector = embeddings.embed_query(user_input)
    results = vector_store.similarity_search_by_vector(query_vector, k=2)
    retrieved_text = " ".join([doc.page_content for doc in results])
    prompt = f"使用以下資料回答玩家問題:\n{retrieved_text}\n問題: {user_input}"
    response = llm.invoke(prompt)
    memory.chat_memory.add_user_message(user_input)
    memory.chat_memory.add_ai_message(response.content)
    return response.content

print("=== RAG + 記憶練功示範 ===")
print(chat_rag("如何提升都市修仙效率"))
