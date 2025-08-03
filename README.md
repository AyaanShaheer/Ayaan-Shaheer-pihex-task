# PiHex Labs – Take-Home Task

An attractive, zero-cost, **FastAPI + Streamlit** knowledge-base assistant that answers questions from the provided 7-document corpus and **always returns JSON that strictly validates** against `answer_schema.json`.

## Quick start (Windows 11 + VS Code)

```powershell
# 1. Clone & enter repo
git clone https://github.com/AyaanShaheer/Ayaan-Shaheer-pihex-task.git
cd pihex-task

# 2. Create & activate venv with uv
uv venv
.\.venv\Scripts\activate

# 3. Install deps
uv pip install -r requirements.txt

# 4. Start backend
python app.py
# → http://127.0.0.1:8000/docs

# 5. (new terminal) Start frontend
streamlit run ui.py
# → http://localhost:8501