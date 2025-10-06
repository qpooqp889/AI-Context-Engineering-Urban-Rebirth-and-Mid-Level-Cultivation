# -*- coding: utf-8 -*-
"""
context_engine_multimodal.py
多模態檢索（文本 + 圖像 + 數據）整合
法寶靈氣運行，查詢火焰法寶即可回傳正確結果
修仙比喻：將天地元素融合入丹田，提升感知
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
# 多模態檢索函數
# ---------------------------
def retrieve_best_match(query):
    query_vec = np.array(embed_query(query)).reshape(1, -1)
    scores = []
    for doc in documents:
        doc_vec = np.array(vectors[doc["text"]]).reshape(1, -1)
        sim = cosine_similarity(query_vec, doc_vec)[0][0]
        scores.append(sim)
    best_idx = int(np.argmax(scores))
    return documents[best_idx], scores[best_idx]

# ---------------------------
# 練功測試
# ---------------------------
if __name__ == "__main__":
    query = "火焰法寶"
    result, score = retrieve_best_match(query)
    
    print(f"查詢：{query}")
    print(f"匹配分數：{score:.2f}")
    print(f"文本: {result['text']}")
    print(f"圖片 URL: {result['image']}")
    print(f"數據: {result['data']}")
    print("-"*40)

    query2 = "雷電法寶"
    result2, score2 = retrieve_best_match(query2)
    
    print(f"查詢：{query2}")
    print(f"匹配分數：{score2:.2f}")
    print(f"文本: {result2['text']}")
    print(f"圖片 URL: {result2['image']}")
    print(f"數據: {result2['data']}")
    print("-"*40)

"""
操作結果示意：
查詢：火焰法寶
匹配分數：1.00
文本: 火焰法寶說明文檔
圖片 URL: https://example.com/fire_talisman.png
數據: {'攻擊力': 200}
----------------------------------------
查詢：雷電法寶
匹配分數：1.00
文本: 雷電法寶說明文檔
圖片 URL: https://example.com/thunder_talisman.png
數據: {'攻擊力': 180}
----------------------------------------

修仙比喻：
丹田中三條法脈運行分明，火焰、冰霜、雷電靈氣各自穩定，查詢火焰法寶時，火焰靈脈共振，精元自然顯現。
"""
