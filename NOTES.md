```markdown
## Architecture & Trade-offs

- **Backend** (`app.py` + `model.py`)  
  FastAPI guarantees every response matches `answer_schema.json` via Pydantic.  
  Retrieval is keyword-based for speed & simplicity; can be swapped with hybrid search later.

- **Frontend** (`ui.py`)  
  Streamlit gives a polished, mobile-friendly UI with zero HTML/CSS. Runs locally; no cloud spend.

- **Validation**  
  `pytest tests/` hits `/ask` and asserts schema compliance—CI-ready.

- **Packaging**  
  Single `requirements.txt` + uv = reproducible installs on Windows, macOS, Linux.  
  Optional Dockerfile bundles both services for reviewers who prefer containers.

- **Extensibility**  
  Replace `model.answer_question()` with vector DB or LLM calls without touching the API layer.