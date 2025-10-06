# -*- coding: utf-8 -*-
"""
template_chain_refiner.py
使用 Chain 結構分階段精煉提示
修仙比喻：如煉丹師三煉丹爐，逐步提純靈藥。
"""

import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain, SequentialChain
from langchain.prompts import PromptTemplate

# 載入環境變數
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.1-8b-instant")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://api.groq.com/openai/v1")

# 初始化 LLM
llm = ChatOpenAI(
    model_name=LLM_MODEL,
    openai_api_key=GROQ_API_KEY,
    openai_api_base=OPENAI_API_BASE,
    temperature=0.3,
)

# --------------------------
# 三階段煉丹（Prompt 精煉流程）
# --------------------------

# 第一步：提煉主題靈氣
prompt1 = PromptTemplate.from_template("請將主題「{topic}」轉為精煉的一句核心概念。")
chain1 = LLMChain(llm=llm, prompt=prompt1, output_key="core")

# 第二步：根據靈氣生成提綱
prompt2 = PromptTemplate.from_template("根據核心概念「{core}」，生成三個要點作為修煉提綱。")
chain2 = LLMChain(llm=llm, prompt=prompt2, output_key="outline")

# 第三步：生成最終修煉計畫
prompt3 = PromptTemplate.from_template("依據提綱「{outline}」，撰寫完整修煉心法內容。")
chain3 = LLMChain(llm=llm, prompt=prompt3, output_key="plan")

# 組合三階段流程
seq_chain = SequentialChain(
    chains=[chain1, chain2, chain3],
    input_variables=["topic"],
    output_variables=["core", "outline", "plan"],
    verbose=True,
)

# --------------------------
# 模擬修煉操作
# --------------------------
if __name__ == "__main__":
    topic = "AI 提示工程修煉"
    result = seq_chain.invoke({"topic": topic})
    print("\n=== 修煉結果 ===")
    print("核心靈氣：", result["core"])
    print("修煉提綱：", result["outline"])
    print("修煉心法：", result["plan"])
