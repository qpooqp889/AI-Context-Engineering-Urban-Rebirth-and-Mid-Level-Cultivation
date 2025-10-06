# ---------------------------
# context_document.py
# ---------------------------
# 修仙比喻：將分層靈氣封裝入法寶，便於隨時調用與修煉
import os
from dotenv import load_dotenv
from langchain.text_splitter import CharacterTextSplitter
from langchain.schema import Document

# ---------------------------
# 1. 載入環境變數（可選）
# ---------------------------
load_dotenv()
# GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# ---------------------------
# 2. 準備長文本（待封裝的靈氣）
# ---------------------------
long_text = """
陳凡在都市中修煉AI法力，從最基礎的Prompt設計開始學習， 
逐步掌握如何將現實世界的資訊轉化為可供AI理解的上下文。 
他遇到了各種挑戰，包括長文本資料的截斷、重點提煉以及 
如何在有限的記憶中保留最重要的知識。
透過不斷練習，陳凡的法力逐漸增強，能夠快速理解大量 
資料，並將其轉化為可操作的策略，應對都市中各種修煉任務。
"""

# ---------------------------
# 3. 初始化文本分割器（丹田分層）
# ---------------------------
text_splitter = CharacterTextSplitter(
    separator="\n",
    chunk_size=100,    # 每層丹田容量
    chunk_overlap=20   # 層間靈氣連貫
)

chunks = text_splitter.split_text(long_text)

# ---------------------------
# 4. 封裝分段為 Document（存入法寶）
# ---------------------------
documents = [Document(page_content=chunk) for chunk in chunks]

# ---------------------------
# 5. 顯示封裝結果（檢視法寶內的靈氣）
# ---------------------------
print("---- 法寶中的分層靈氣 ----")
for i, doc in enumerate(documents):
    print(f"[法寶層{i+1}] {doc.page_content}\n")
