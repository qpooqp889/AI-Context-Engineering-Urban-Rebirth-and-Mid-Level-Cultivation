# -*- coding: utf-8 -*-
"""
修煉篇：FewShotPromptTemplate — 模仿語氣與風格
修仙比喻：此術如同「煉丹初火」，必先熟記前人丹方，方能煉出穩定靈丹。
"""

from langchain.prompts import FewShotPromptTemplate, PromptTemplate

# Step 1️⃣: 定義範例
examples = [
    {"input": "寫一段科技新聞摘要", "output": "【靈訊速報】AI 靈識再突破，開啟修真新時代。"},
    {"input": "寫一段浪漫故事開頭", "output": "【心湖漣漪】月光下的靈氣微動，兩心相互呼應。"}
]

# Step 2️⃣: 定義範例模板
example_prompt = PromptTemplate(
    input_variables=["input", "output"],
    template="使用者需求：{input}\nAI回覆：{output}"
)

# Step 3️⃣: 結合 FewShotPromptTemplate
few_shot_prompt = FewShotPromptTemplate(
    examples=examples,
    example_prompt=example_prompt,
    prefix="以下是不同風格的靈氣文字煉製樣本：",
    suffix="現在請根據以上格式，完成：{input}",
    input_variables=["input"]
)

# Step 4️⃣: 示範生成提示
final_prompt = few_shot_prompt.format(input="寫一段勵志語錄")
print(final_prompt)
