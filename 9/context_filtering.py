# -*- coding: utf-8 -*-
"""
真氣迴流術：過濾低相關內容
修仙比喻：排除雜氣，使丹田真氣更純
"""

import numpy as np

# 模擬文本與向量
texts = [
    "陳凡學會AI基礎心法",
    "都市修仙者可利用向量資料庫快速檢索法術知識",
    "持續練習Prompt設計提升效率",
    "吃了晚餐，很飽",
    "貓咪在陽台曬太陽"
]

vectors = np.array([
    [0.9,0.1,0,0,0,0,0,0],
    [0.8,0.2,0,0,0,0,0,0],
    [0.85,0.15,0,0,0,0,0,0],
    [0,0,0.9,0,0,0,0,0],
    [0,0,0.8,0,0,0,0,0]
])

query_vector = np.array([[0.9,0.1,0,0,0,0,0,0]])

# 計算餘弦相似度
sim = np.dot(vectors, query_vector.T) / (np.linalg.norm(vectors, axis=1, keepdims=True) * np.linalg.norm(query_vector))

# 閾值過濾
threshold = 0.7
filtered_texts = [t for t,s in zip(texts, sim.flatten()) if s>=threshold]

print("=== 過濾後文本（精純真氣） ===")
for t in filtered_texts:
    print("-", t)
