"""
Vector Store and RAG Pipeline Module
Handles embeddings, FAISS indexing, and semantic search
"""

import os
import pickle
import numpy as np
from typing import List

try:
    from sentence_transformers import SentenceTransformer
    HAVE_SENT_TRANSFORMERS = True
except Exception:
    SentenceTransformer = None
    HAVE_SENT_TRANSFORMERS = False

try:
    import faiss
    USE_FAISS = True
except Exception:
    faiss = None
    USE_FAISS = False


# Initialize embedding model
if HAVE_SENT_TRANSFORMERS:
    embed_model = SentenceTransformer('multi-qa-MiniLM-L6-cos-v1')
else:
    # Fallback basic embedder
    _FALLBACK_DIM = 768

    def _basic_embed_texts(texts):
        arr = np.zeros((len(texts), _FALLBACK_DIM), dtype=np.float32)
        for i, t in enumerate(texts):
            for w in str(t).split():
                idx = abs(hash(w)) % _FALLBACK_DIM
                arr[i, idx] += 1.0
        norms = np.linalg.norm(arr, axis=1, keepdims=True)
        norms = np.where(norms == 0, 1e-9, norms)
        return arr / norms

    class _BasicEmbedder:
        def encode(self, texts, convert_to_numpy=False):
            is_list = isinstance(texts, (list, tuple))
            items = list(texts) if is_list else [texts]
            arr = _basic_embed_texts(items)
            if not is_list and convert_to_numpy is False:
                return arr[0].tolist()
            return arr if convert_to_numpy else arr.tolist()

    embed_model = _BasicEmbedder()


def _ensure_embeddings_dir(index_path: str):
    """Ensure embeddings directory exists."""
    d = os.path.dirname(index_path)
    if d and not os.path.exists(d):
        os.makedirs(d, exist_ok=True)


def build_vectorstore(texts: List[str], index_path: str = "embeddings/vectordb") -> None:
    """Build and persist FAISS index with embeddings.

    Args:
        texts: List of text chunks to embed
        index_path: Path to save the index
    """
    _ensure_embeddings_dir(index_path)

    # Generate embeddings
    embeddings = embed_model.encode(texts, convert_to_numpy=True)

    if USE_FAISS:
        # Use FAISS for efficient similarity search
        index = faiss.IndexFlatL2(embeddings.shape[1])
        index.add(embeddings)
        faiss.write_index(index, f"{index_path}.index")
    else:
        # Fallback: save embeddings as numpy
        np.save(f"{index_path}_embeddings.npy", embeddings)

    # Save text chunks for retrieval
    with open(f"{index_path}_texts.pkl", "wb") as f:
        pickle.dump(texts, f)


def retrieve_relevant_chunks(
    query: str,
    k: int = 3,
    index_path: str = "embeddings/vectordb",
    score_threshold: float = 0.3
) -> List[str]:
    """Retrieve relevant text chunks for a query using semantic similarity.

    Args:
        query: Query text
        k: Number of chunks to retrieve
        index_path: Path to the vector index
        score_threshold: Similarity threshold for retrieval

    Returns:
        List of relevant text chunks
    """
    texts_path = f"{index_path}_texts.pkl"
    if not os.path.exists(texts_path):
        return []

    with open(texts_path, "rb") as f:
        texts = pickle.load(f)

    query_embedding = embed_model.encode([query], convert_to_numpy=True)

    if USE_FAISS:
        try:
            index = faiss.read_index(f"{index_path}.index")
            distances, indices = index.search(np.array(query_embedding), k)

            relevant_chunks = []
            for distance, idx in zip(distances[0], indices[0]):
                if idx < 0 or idx >= len(texts):
                    continue
                # FAISS returns L2 distances; convert to similarity score
                similarity = 1 / (1 + distance)
                if similarity >= score_threshold:
                    relevant_chunks.append(texts[idx])

            return relevant_chunks
        except Exception:
            # Fallback to numpy if FAISS fails
            pass

    # Numpy fallback: cosine similarity
    emb_path = f"{index_path}_embeddings.npy"
    if not os.path.exists(emb_path):
        return []

    embeddings = np.load(emb_path)

    # Normalize embeddings for cosine similarity
    emb_norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
    safe_emb_norms = np.where(emb_norms == 0, 1e-9, emb_norms)
    emb_unit = embeddings / safe_emb_norms

    q = query_embedding[0]
    q_norm = np.linalg.norm(q)
    if q_norm == 0:
        return []
    q_unit = q / q_norm

    # Compute cosine similarity
    sims = np.dot(emb_unit, q_unit)
    topk_idx = np.argsort(sims)[-k:][::-1]

    relevant_chunks = []
    for idx in topk_idx:
        if sims[idx] >= score_threshold:
            relevant_chunks.append(texts[int(idx)])

    return relevant_chunks


def clear_vectorstore(index_path: str = "embeddings/vectordb") -> None:
    """Clear/delete the vector store.

    Args:
        index_path: Path to the vector index
    """
    try:
        if os.path.exists(f"{index_path}.index"):
            os.remove(f"{index_path}.index")
        if os.path.exists(f"{index_path}_embeddings.npy"):
            os.remove(f"{index_path}_embeddings.npy")
        if os.path.exists(f"{index_path}_texts.pkl"):
            os.remove(f"{index_path}_texts.pkl")
    except Exception as e:
        print(f"Error clearing vectorstore: {e}")

