# -*- coding: utf-8 -*-
"""
context_engine_rag_agent.py
RAG + Agent 結合，生成個性化修仙攻略
修仙比喻：吸靈氣，精煉法寶，功力倍增
"""

from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# ---------------------------
# 模擬法寶資料庫
# ---------------------------
documents = [
    {
        "text": "火焰法寶說明文檔",
        "image": "https://example.com/fire_talisman.png",
        "data": {"攻擊力": 200}
    },
    {
        "text": "冰霜法寶說明文檔",
        "image": "https://example.com/ice_talisman.png",
        "data": {"攻擊力": 120}
    },
    {
        "text": "雷電法寶說明文檔",
        "image": "https://example.com/thunder_talisman.png",
        "data": {"攻擊力": 180}
    }
]

# ---------------------------
# 固定向量模擬 Embeddings
# ---------------------------
vectors = {
    "火焰法寶說明文檔": [1, 0, 0],
    "冰霜法寶說明文檔": [0, 1, 0],
    "雷電法寶說明文檔": [0, 0, 1]
}

def embed_query(query_text):
    if "火焰" in query_text:
        return [1, 0, 0]
    elif "冰霜" in query_text:
        return [0, 1, 0]
    elif "雷電" in query_text:
        return [0, 0, 1]
    return [0, 0, 0]

# ---------------------------
# RAG 檢索函數
# ---------------------------
def retrieve_docs(query, top_k=1):
    query_vec = np.array(embed_query(query)).reshape(1, -1)
    scores = []
    for doc in documents:
        doc_vec = np.array(vectors[doc["text"]]).reshape(1, -1)
        sim = cosine_similarity(query_vec, doc_vec)[0][0]
        scores.append(sim)
    # 排序取 top_k
    top_indices = np.argsort(scores)[::-1][:top_k]
    return [documents[i] for i in top_indices], [scores[i] for i in top_indices]

# ---------------------------
# Dummy Agent：整合檢索結果生成攻略
# ---------------------------
def generate_strategy(query):
    docs, scores = retrieve_docs(query)
    strategy_text = f"針對【{query}】的修仙攻略如下：\n"
    for doc, score in zip(docs, scores):
        strategy_text += f"- 法寶: {doc['text']}, 攻擊力: {doc['data']['攻擊力']}, 匹配度: {score:.2f}\n"
    strategy_text += "建議：吸取靈氣，循序施展法寶，以提升修為。\n"
    return strategy_text

# ---------------------------
# 練功測試
# ---------------------------
if __name__ == "__main__":
    query = "火焰法寶"
    strategy = generate_strategy(query)
    print(strategy)

    query2 = "雷電法寶"
    strategy2 = generate_strategy(query2)
    print(strategy2)

"""
操作結果示意：
針對【火焰法寶】的修仙攻略如下：
- 法寶: 火焰法寶說明文檔, 攻擊力: 200, 匹配度: 1.00
建議：吸取靈氣，循序施展法寶，以提升修為。

針對【雷電法寶】的修仙攻略如下：
- 法寶: 雷電法寶說明文檔, 攻擊力: 180, 匹配度: 1.00
建議：吸取靈氣，循序施展法寶，以提升修為。

修仙比喻：
丹田吸收天地靈氣後，法寶在靈脈中共振，Agent整合各脈靈氣運轉，生成個性化攻略。
"""
