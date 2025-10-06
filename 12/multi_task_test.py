"""
multi_task_test.py
測試多任務場景（同時檢索多個法寶/攻略）
同時運行多條靈脈，內功運行更穩
"""

tasks = ["火焰法寶", "雷電法寶"]
documents = ["火焰法寶說明", "冰霜法寶說明", "雷電法寶說明"]
vectors = [[1,0,0],[0,1,0],[0,0,1]]

for task in tasks:
    query_vector = [1,0,0] if task=="火焰法寶" else [0,0,1]
    scores = [sum([a*b for a,b in zip(query_vector, v)]) for v in vectors]
    best_match = documents[scores.index(max(scores))]
    print(f"{task}最佳匹配: {best_match}")
