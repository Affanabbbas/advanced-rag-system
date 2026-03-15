
import faiss
import numpy as np

index = None
stored_chunks = []

def build_faiss_index(vectors, chunks):
    global index, stored_chunks
    dim = len(vectors[0])
    index = faiss.IndexFlatL2(dim)
    vectors = np.array(vectors).astype("float32")
    index.add(vectors)
    stored_chunks = chunks

def search(query_vector, k=3):
    D, I = index.search(np.array([query_vector]).astype("float32"), k)
    return [stored_chunks[i] for i in I[0]]
