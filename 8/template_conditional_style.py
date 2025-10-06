# -*- coding: utf-8 -*-
"""
修煉篇：條件式模板選擇術
修仙比喻：此法如「五行陣法」，靈氣循環，隨心轉化攻防。
新版 LangChain 無 ConditionalPromptTemplate，改以條件函式模擬。
"""

from langchain.prompts import PromptTemplate

# 定義不同風格模板
tech_prompt = PromptTemplate.from_template("撰寫一篇科技風格文章，主題：{topic}")
emotional_prompt = PromptTemplate.from_template("以柔性語氣描述感性故事，主題：{topic}")
business_prompt = PromptTemplate.from_template("撰寫一篇商業策略分析，主題：{topic}")
default_prompt = PromptTemplate.from_template("一般主題描述：{topic}")

# 條件式選擇函式
def conditional_prompt_select(topic: str):
    """根據主題自動選擇對應模板"""
    if "科技" in topic:
        chosen_prompt = tech_prompt
    elif "愛情" in topic or "情感" in topic:
        chosen_prompt = emotional_prompt
    elif "市場" in topic or "商業" in topic:
        chosen_prompt = business_prompt
    else:
        chosen_prompt = default_prompt

    # 格式化輸出
    return chosen_prompt.format(topic=topic)

# 範例運行
if __name__ == "__main__":
    topics = [
        "AI 科技的未來",
        "愛情中的情感交流",
        "市場行銷策略",
        "靈氣修煉入門"
    ]

    for t in topics:
        result = conditional_prompt_select(t)
        print("🧩 主題：", t)
        print(result)
        print("-" * 40)
