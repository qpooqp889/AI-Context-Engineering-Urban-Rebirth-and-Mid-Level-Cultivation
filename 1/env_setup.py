# ---------------------------
# env_setup.py
# ---------------------------
# 修仙比喻：打通丹田，準備注入天地靈氣（安裝套件+建立法寶密鑰）
import sys
import subprocess
import os
import random
import string

# ---------------------------
# 1. 檢查 Python 版本
# ---------------------------
print(f"當前 Python 版本: {sys.version}")

# ---------------------------
# 2. 安裝必要套件
# ---------------------------
required_packages = ["faiss-cpu", "python-dotenv", "langchain_openai","langchain","langchain-community","chromadb","scikit-learn","matplotlib"]
for package in required_packages:
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

print("丹田充能完成，法寶套件已就位！")

# ---------------------------
# 3. 建立 .env 檔（含虛擬 API Key）
# ---------------------------
env_path = ".env"


if not os.path.exists(env_path):
    with open(env_path, "w") as f:
        f.write(f"GROQ_API_KEY=生成.env檔案，請在.env檔案更改api key\n")
        f.write("LLM_MODEL=llama-3.1-8b-instant\n")
        f.write("OPENAI_API_BASE=https://api.groq.com/openai/v1\n")
    print(".env 檔已建立，包含虛擬 API Key，可先練習程式架構。")
else:
    print(".env 檔已存在，跳過建立。")

print("法寶密鑰準備完成，可以開始都市修仙練功！")
