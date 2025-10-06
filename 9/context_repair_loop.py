# -*- coding: utf-8 -*-
"""
內功微調篇：迭代修正流程
修仙比喻：內視氣流循環，微調至最佳運行狀態
"""

import numpy as np

texts = ["心法入門","快速檢索法術知識","練習Prompt設計"]
vectors = np.array([[0.9,0.1,0,0,0,0,0,0],
                    [0.85,0.15,0,0,0,0,0,0],
                    [0.8,0.2,0,0,0,0,0,0]])
ideal_vector = np.array([0.88,0.12,0,0,0,0,0,0])

for step in range(3):
    sims = np.dot(vectors, ideal_vector) / (np.linalg.norm(vectors, axis=1) * np.linalg.norm(ideal_vector))
    print(f"=== 第 {step+1} 次微調 ===")
    for t,s in zip(texts,sims):
        print(f"{t}: 分數 {s:.2f}")
    # 修正：將向量向理想向量偏移一點
    vectors = vectors + 0.01*(ideal_vector - vectors)
