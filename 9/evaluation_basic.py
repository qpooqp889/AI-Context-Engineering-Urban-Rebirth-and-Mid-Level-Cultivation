# -*- coding: utf-8 -*-
"""
靈鏡照心訣
功能：使用自動化比較檢驗多版本回覆品質
操作示意：
> 輸入: 多版本回覆
> 輸出: 評分結果
修仙比喻：以照心靈鏡觀察功法缺陷
"""

from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

responses = [
    np.array([0.1, 0.2, 0.3]),
    np.array([0.1, 0.21, 0.29])
]

similarity = cosine_similarity([responses[0]], [responses[1]])[0][0]
print(f"回覆相似度評估: {similarity:.4f}")
