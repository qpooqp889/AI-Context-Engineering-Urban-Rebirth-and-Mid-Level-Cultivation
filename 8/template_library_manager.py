# -*- coding: utf-8 -*-
"""
修煉篇：Prompt 模板管理系統
修仙比喻：此術如「典籍收藏」，記錄千年心法，供後人修煉。
"""

from langchain.prompts import PromptTemplate

prompt_library = {
    "summary": PromptTemplate.from_template("請總結以下內容：{text}"),
    "emotion": PromptTemplate.from_template("請以溫柔語氣回覆：{message}"),
    "analysis": PromptTemplate.from_template("分析這段內容的邏輯重點：{text}")
}

# 範例應用
selected_prompt = prompt_library["emotion"]
output = selected_prompt.format(message="我今天心情有點低落。")
print(output)
