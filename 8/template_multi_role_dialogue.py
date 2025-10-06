# -*- coding: utf-8 -*-
"""
修煉篇：多角色對話生成
修仙比喻：導師傳心法、學徒提疑問、靈體回應，三魂共煉成真。
"""

from langchain.prompts import PromptTemplate

dialogue_template = PromptTemplate.from_template("""
【導師】：「{teacher}」
【學徒】：「{student}」
【靈體 AI】：「{ai_reply}」
""")

dialogue = dialogue_template.format(
    teacher="煉丹之法，講究心火與真氣的平衡。",
    student="若心火過旺，丹藥易毀，該如何控制？",
    ai_reply="以靈氣循環引導，控制輸入節奏，即可穩煉成功。"
)

print(dialogue)
