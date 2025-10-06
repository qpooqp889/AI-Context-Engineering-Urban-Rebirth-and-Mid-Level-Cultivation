# -*- coding: utf-8 -*-
"""
context_engine_dynamic_prompt.py
修煉篇：根據檢索結果生成動態 Prompt
修仙比喻：法寶自動感知戰局，施展最佳法術，靈氣隨境而動
"""

import os
from langchain_community.vectorstores import Chroma
from langchain.schema.embeddings import Embeddings
from langchain.memory import ConversationBufferMemory

# ---------------------------
# 模擬 Embeddings（免 API Key）
# ---------------------------
class DummyEmbeddings(Embeddings):
    def embed_documents(self, texts):
        import random
        return [[random.random() for _ in range(8)] for t in texts]

    def embed_query(self, text):
        import random
        return [random.random() for _ in range(8)]

embeddings = DummyEmbeddings()

# ---------------------------
# 建立 Chroma 向量庫
# ---------------------------
persist_directory = "./chroma_dynamic_prompt"
collection_name = "urban_rebirth_dynamic"

docs = [
    "陳凡掌握都市修仙基礎心法",
    "修仙者需根據情況靈活運用法術",
    "AI Prompt 可自動生成多種策略"
]

vectorstore = Chroma.from_texts(
    texts=docs,
    embedding=embeddings,
    persist_directory=persist_directory,
    collection_name=collection_name
)

# ---------------------------
# 記憶管理
# ---------------------------
short_term_memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
long_term_memory = ConversationBufferMemory(memory_key="long_term", return_messages=True)

# ---------------------------
# 動態 Prompt 生成函式
# ---------------------------
def generate_dynamic_prompt(user_input: str):
    # 1. 向量檢索
    results = vectorstore.similarity_search(user_input, k=2)
    retrieved_texts = [r.page_content for r in results]

    # 2. 生成動態 Prompt（模擬）
    dynamic_prompt = f"基於以下信息，為玩家生成最佳策略：\n{retrieved_texts}\n玩家問題：{user_input}"

    # 3. 更新短期記憶
    short_term_memory.save_context({"input": user_input}, {"output": dynamic_prompt})

    # 4. 更新長期記憶
    long_term_summary = " | ".join(retrieved_texts)
    long_term_memory.save_context({"input": user_input}, {"output": long_term_summary})

    # 5. 返回結果
    return {
        "user_input": user_input,
        "retrieved_texts": retrieved_texts,
        "dynamic_prompt": dynamic_prompt,
        "short_term_memory": short_term_memory.buffer,
        "long_term_memory": long_term_memory.buffer
    }

# ---------------------------
# 練功示範
# ---------------------------
if __name__ == "__main__":
    queries = [
        "AI 修仙助手應對突發戰局",
        "如何靈活使用法術提升戰力",
        "Prompt 設計自動策略"
    ]

    for q in queries:
        result = generate_dynamic_prompt(q)
        print("===== 查詢 =====")
        print(f"玩家問題: {result['user_input']}")
        print(f"檢索結果: {result['retrieved_texts']}")
        print(f"生成的動態 Prompt:\n{result['dynamic_prompt']}")
        print(f"短期記憶: {result['short_term_memory'][-1]}")
        print(f"長期記憶: {result['long_term_memory'][-1]}")
        print("\n")
