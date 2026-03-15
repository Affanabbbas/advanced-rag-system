
# Advanced RAG System (FAISS + LangChain + FastAPI + Streamlit)

This project includes:
- Document ingestion
- Chunking
- Embeddings (SentenceTransformers)
- Vector DB (FAISS)
- RAG Retrieval
- Reranking (optional)
- FastAPI backend for querying
- Streamlit UI frontend

## Run Backend
```
uvicorn api.main:app --reload
```

## Run Frontend
```
streamlit run ui/app.py
```
