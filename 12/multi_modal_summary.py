"""
multi_modal_summary.py
多模態資訊整合，生成統合報告
文、圖、數據合一，感知天地元素
"""

# 模擬文本 + 圖像 + 數據
items = [
    {"text":"火焰法寶說明","image":"fire.png","stats":{"攻擊力":100}},
    {"text":"冰霜法寶說明","image":"ice.png","stats":{"攻擊力":80}}
]

# 統合檢索
query = "火焰法寶"
for item in items:
    if query in item["text"]:
        print("匹配文檔:", item["text"])
        print("圖片:", item["image"])
        print("數據:", item["stats"])
