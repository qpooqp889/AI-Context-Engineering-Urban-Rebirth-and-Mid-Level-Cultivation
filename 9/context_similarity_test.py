# -*- coding: utf-8 -*-
"""
靈氣共振法
功能：使用向量相似度計算上下文影響
操作示意：
> 輸入: 文本 A, 文本 B
> 輸出: 相似度分數
修仙比喻：測量兩條靈脈的共鳴程度
"""

from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# 模擬文本向量
vec_a = np.array([0.1, 0.3, 0.5, 0.7])
vec_b = np.array([0.1, 0.31, 0.48, 0.69])

sim = cosine_similarity([vec_a], [vec_b])[0][0]
print(f"文本相似度: {sim:.4f}")
