# -*- coding: utf-8 -*-
"""
飛升試煉場：上下文評估可視化
修仙比喻：登上雲台觀戰，監察自身靈力波動
"""

import numpy as np
import matplotlib.pyplot as plt

texts = ["心法入門","快速檢索法術知識","練習Prompt設計"]
scores = [0.92, 0.85, 0.80]

plt.barh(texts, scores, color='skyblue')
plt.xlabel("精純度分數")
plt.title("上下文精純度評估")
plt.xlim(0,1)
plt.show()
