"""
memory_reuse_demo.py
展示上下文記憶重用，提升效率
真氣循環不息，功力倍增
"""

# 模擬簡單記憶
memory = []

queries = ["火焰法寶", "冰霜法寶", "火焰法寶"]
documents = ["火焰法寶說明", "冰霜法寶說明"]
vectors = [[1,0],[0,1]]

for q in queries:
    # 查記憶
    cached = next((m for m in memory if m["query"]==q), None)
    if cached:
        print(f"從記憶中取出: {cached['result']}")
        continue
    # 檢索
    query_vector = [1,0] if q=="火焰法寶" else [0,1]
    scores = [sum([a*b for a,b in zip(query_vector,v)]) for v in vectors]
    best_match = documents[scores.index(max(scores))]
    memory.append({"query":q,"result":best_match})
    print(f"檢索結果: {best_match}")
