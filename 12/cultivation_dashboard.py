"""
cultivation_dashboard.py
可視化修煉進度與技能掌握程度
登仙雲台，觀察自身靈力波動與修煉成果
"""

# 模擬修煉進度
skills = {"火焰法寶":80, "冰霜法寶":50, "雷電法寶":70}

print("=== 修煉進度儀表板 ===")
for skill, progress in skills.items():
    bar = "█"*int(progress/10) + "-"*(10-int(progress/10))
    print(f"{skill}: [{bar}] {progress}%")
