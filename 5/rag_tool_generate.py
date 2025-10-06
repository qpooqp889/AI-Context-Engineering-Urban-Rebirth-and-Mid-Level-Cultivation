"""
rag_tool_generate.py
RAG + Tool 結合生成回答
先吸靈氣，再精煉法寶，功力倍增

操作示意：
> 輸入: 如何快速修煉AI Context Engineering
> 輸出: Agent 檢索 Chroma 向量資料庫後生成精煉回答
"""

import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOpenAI
from langchain.vectorstores import Chroma
from langchain.schema.embeddings import Embeddings
from langchain.agents import Tool, initialize_agent, AgentType

# ---------------------------
# 1. 載入環境變數
# ---------------------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")
PERSIST_DIR = "./chroma_db"

# ---------------------------
# 2. 初始化 LLM
# ---------------------------
llm = ChatOpenAI(
    model_name=LLM_MODEL,
    openai_api_key=GROQ_API_KEY,
    temperature=0
)

# ---------------------------
# 3. 自定義 Embeddings（將文字轉向量）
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
# 4. 載入 Chroma 向量資料庫（RAG）
# ---------------------------
vector_store = Chroma(
    collection_name="urban_xiuxian",
    embedding_function=embeddings,
    persist_directory=PERSIST_DIR
)

# ---------------------------
# 5. 定義工具（法寶工具）
# ---------------------------
def fire_spell(input_str: str):
    return "釋放火焰法術，灼燒敵人！"

def ice_spell(input_str: str):
    return "釋放冰凍法術，減緩敵人行動！"

def heal_spell(input_str: str):
    return "施放治療法術，回復自身或隊友生命！"

tools = [
    Tool("FireSpell", fire_spell, "火焰法術"),
    Tool("IceSpell", ice_spell, "冰凍法術"),
    Tool("HealSpell", heal_spell, "治療法術"),
]

# ---------------------------
# 6. 初始化 Agent
# ---------------------------
agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

# ---------------------------
# 7. 查詢 RAG + Agent 生成回答
# ---------------------------
query = "如何快速修煉AI Context Engineering"
query_vector = embeddings.embed_query(query)
retrieved_docs = vector_store.similarity_search_by_vector(query_vector, k=2)

# 將檢索結果整合成 context
context_text = "\n".join([doc.page_content for doc in retrieved_docs])
prompt = f"根據以下法力靈氣，回答問題:\n{context_text}\n問題: {query}"

# 使用 Agent 生成回答
final_answer = agent.run(prompt)

# ---------------------------
# 8. 顯示結果
# ---------------------------
print("=== RAG + Tool 最終回答 ===")
print(final_answer)
