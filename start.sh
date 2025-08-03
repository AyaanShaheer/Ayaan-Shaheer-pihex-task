#!/bin/bash
uvicorn app:app --host 0.0.0.0 --port 8000 &
streamlit run ui.py --server.address 0.0.0.0 --server.port 8501 --server.headless true
wait