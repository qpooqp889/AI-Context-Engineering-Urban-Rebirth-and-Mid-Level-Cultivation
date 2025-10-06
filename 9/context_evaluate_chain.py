# -*- coding: utf-8 -*-
"""
真氣迴流術（context_filtering.py）
功能：透過簡單規則或分數閾值，過濾掉低相關或噪音內容。
修仙比喻：排除雜氣，使丹田真氣更純，精純法力集中。
"""

import numpy as np

# ---------------------------
# 1. 模擬文本與查詢向量（8維）
# ---------------------------
texts = [
    "陳凡學會AI基礎心法",
    "都市修仙者可利用向量資料庫快速檢索法術知識",
    "持續練習Prompt設計提升效率",
    "今天吃了晚餐，很飽",
    "貓咪在陽台曬太陽"
]

# 模擬向量（通常由 embeddings 生成）
vectors = np.array([
    [0.9, 0.1, 0, 0, 0, 0, 0, 0],
    [0.8, 0.2, 0, 0, 0, 0, 0, 0],
    [0.85, 0.15, 0, 0, 0, 0, 0, 0],
    [0, 0, 0.9, 0, 0, 0, 0, 0],
    [0, 0, 0.8, 0, 0, 0, 0, 0]
])

# 查詢向量
query_vector = np.array([[0.9, 0.1, 0, 0, 0, 0, 0, 0]])

# ---------------------------
# 2. 計算餘弦相似度
# ---------------------------
def cosine_similarity(vec_a, vec_b):
    a_norm = np.linalg.norm(vec_a, axis=1, keepdims=True)
    b_norm = np.linalg.norm(vec_b, axis=1, keepdims=True)
    sim = np.dot(vec_a, vec_b.T) / (a_norm * b_norm.T)
    return sim

similarities = cosine_similarity(vectors, query_vector).flatten()

# ---------------------------
# 3. 設定閾值過濾（score >= 0.7）
# ---------------------------
threshold = 0.7
filtered_texts = [text for text, score in zip(texts, similarities) if score >= threshold]

# ---------------------------
# 4. 顯示結果
# ---------------------------
print("=== 原始文本 ===")
for t in texts:
    print("-", t)

print("\n=== 過濾後文本（真氣精純） ===")
for t in filtered_texts:
    print("-", t)

print("\n=== 相似度分數 ===")
for t, s in zip(texts, similarities):
    print(f"{t}: {s:.2f}")
