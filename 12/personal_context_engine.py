"""
personal_context_engine.py
建立個人化 Context Engine 流程
丹田自主運行，法寶靈氣自動流轉
"""

# 模擬向量資料庫
documents = ["火焰法寶說明", "冰霜法寶說明", "雷電法寶說明"]
vectors = [[1,0,0], [0,1,0], [0,0,1]]

# 簡單檢索
query_vector = [1,0,0]  # 玩家查詢火焰法寶
scores = [sum([a*b for a,b in zip(query_vector, v)]) for v in vectors]

# 操作結果示意
best_match = documents[scores.index(max(scores))]
print(f"最佳匹配文檔: {best_match}")  # 火焰法寶說明
