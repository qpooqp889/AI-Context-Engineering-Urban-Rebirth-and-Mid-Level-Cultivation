
## 安裝 Python 虛擬環境說明

1. 安裝 Python（建議 3.8 以上版本）。
2. 開啟命令提示字元（cmd），切換到本專案資料夾。
3. 建立虛擬環境：
	```cmd
	python -m venv venv
	```
4. 啟動虛擬環境：
	```cmd
	venv\Scripts\activate
	```
5. 安裝所需套件：
	```cmd
	pip install -r requirements.txt
	```


## 專案結構說明

此專案以教學示範為主，包含多個範例目錄與向量檢索、RAG、記憶體（memory）、Chain、Template 等實作範例。

- `1/` - 入門、簡單的 LLM 與向量示範（`llm_test.py`, `vector_intro.py` 等）
- `2/` - Prompt 與互動式示範（Prompt 模板與互動程式）
- `3/` - 文件、切分與向量化相關（Document、Splitter、Vectorstore 操作）
- `4/` - 向量資料庫範例：Chroma / FAISS 等 store 與 RAG 產生流程
- `5/` - Tools 與 Agent 示範（tools 與 agent 多工具範例）
- `6/` - 記憶體（memory）相關示範與摘要/回放
- `7/` - Chain 與流程控制（Sequential、Branch、Error handling）
- `8/` - Prompt template 與 refiner 範例
- `9/` - 評估、品質檢查與相似度測試
- `10/` - 多模態（text/image/data）與 Chroma 範例
- `11/` - Context Engine 與進階記憶體/多模態整合示範
- `12/` - Dashboard / 多工作示範與個人化 Context Engine
- `chroma_dynamic_prompt/`, `chroma_memory/` - 範例的 Chroma local DB 資料目錄

以上檔案大多為示範腳本，會使用 `langchain` 生態系套件串接向量資料庫（Chroma / FAISS）、模型介面與記憶體管理。

## requirements.txt（自動產生候選套件）

專案中檢測到下列常見第三方套件；已將它們列為 `requirements.txt` 的候選項目（若專案中使用特定版本，請在安裝前手動 pin 版本）：

- python-dotenv
- numpy
- scikit-learn
- matplotlib
- langchain
- langchain-community
- chromadb
- faiss-cpu
- openai
- tqdm

說明：部分檔案會 import `langchain_openai`、`langchain_community` 或從 `langchain.vectorstores`/`langchain_community.vectorstores` 使用 `Chroma` / `FAISS`。這些通常會由 `langchain` 與社群延伸套件（`langchain-community`）以及對應的 DB driver（如 `chromadb`、`faiss-cpu`）提供。

若遇到安裝問題，建議先建立並啟動虛擬環境，再逐一安裝並測試：

Windows (cmd):
```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux (bash / zsh):
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 注意：FAISS 與 GPU
若要在 GPU 上使用 FAISS，請參考 `faiss` 官方安裝指引；常見作法是安裝 `faiss-cpu`（無 GPU）或 `faiss-gpu`（需 CUDA 與相容驅動），在無 GPU 的開發機上建議使用 `faiss-cpu`。

## 關於 GROQ_API_KEY（設定與申請步驟）

若專案需要使用 GROQ 的 API（或類似提供者），通常流程如下：

1. 前往 GROQ 官方網站（例如搜尋「GROQ API」或造訪提供者的官方頁面）。
2. 註冊帳號並完成 email 驗證。
3. 登入後前往「API Keys」、「開發者」或「設定」頁面（不同供應商名稱可能略有差異）。
4. 建立新的 API Key（通常會描述用途並給予命名），系統會顯示一次性的金鑰字串。
5. 將取得的金鑰安全地存放在專案根目錄的 `.env` 檔案中，例如：

```
GROQ_API_KEY=your_groq_api_key_here
OTHER_API_KEY=...
```

6. 程式內使用 `python-dotenv` 或環境變數讀取該金鑰，範例：

```python
from dotenv import load_dotenv
import os

load_dotenv()
groq_key = os.getenv('GROQ_API_KEY')
```

安全性提醒：不要把 `.env` 或含金鑰的檔案納入版本控制（請加入 `.gitignore`）。若要在 CI/CD 或生產環境使用，請改用平台的 secret 管理功能。

---

## 開始測試（快速檢查）

1. 建議先在虛擬環境安裝依賴：

Windows:
```cmd
venv\Scripts\activate
pip install -r requirements.txt
```

macOS:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

2. 嘗試執行其中一個簡單範例（例如 `1\llm_test.py` 或 `1\vector_intro.py`）：

Windows:
```cmd
python 1\llm_test.py
```

macOS:
```bash
python3 1/llm_test.py
```

如果執行時遇到缺少套件或 ImportError，請將錯誤訊息貼上來，我會協助補上相對應的套件名稱或版本。


## Python Virtual Environment Setup Instructions

1. Install Python (recommended version 3.8 or above).
2. Open Command Prompt (cmd) and navigate to the project folder.
3. Create a virtual environment:
	```cmd
	python -m venv venv
	```
4. Activate the virtual environment:
	```cmd
	venv\Scripts\activate
	```
5. Install required packages:
	```cmd
	pip install -r requirements.txt
	```
