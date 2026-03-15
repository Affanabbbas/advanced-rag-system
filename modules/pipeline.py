
from modules.loader import load_documents
from modules.chunker import chunk_documents
from modules.embedder import embed_chunks, model
from modules.vectorstore import build_faiss_index, search

docs = load_documents("data")
chunks = chunk_documents(docs)
vectors = embed_chunks(chunks)
build_faiss_index(vectors, chunks)

def rag_answer(query):
    q_emb = model.encode([query])[0]
    context_chunks = search(q_emb, k=3)
    context = "\n".join(context_chunks)
    return f"Context:\n{context}\n\nAnswer: (LLM placeholder)"
