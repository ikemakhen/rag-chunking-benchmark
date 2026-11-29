import re
import numpy as np
from sentence_transformers import CrossEncoder
from src.embed_index import model

# required by the BGE model: goes in front of questions only, never chunks
QUERY_PREFIX = "Represent this sentence for searching relevant passages: "
CANDIDATES = 50      # candidates taken from each retriever before fusion
RERANK_POOL = 20     # how many hybrid results the reranker re-scores
_reranker = None


def tokenize(text):
    return re.findall(r"\w+", text.lower())


def _result(chunk, chunk_id, score):
    return {"chunk_id": chunk_id, "doc_id": chunk["doc_id"],
            "doc_type": chunk["doc_type"], "start": chunk["start"],
            "end": chunk["end"], "text": chunk["text"], "score": float(score)}


def dense_search(ctx, question, k=10):
    q_vec = model.encode(QUERY_PREFIX + question, normalize_embeddings=True)
    res = ctx["collection"].query(query_embeddings=[q_vec.tolist()],
                                  n_results=min(k, len(ctx["chunks"])))
    return [_result(ctx["chunks"][int(i)], int(i), 1 - d)
            for i, d in zip(res["ids"][0], res["distances"][0])]


def bm25_search(ctx, question, k=10):
    scores = ctx["bm25"].get_scores(tokenize(question))
    top = np.argsort(scores)[::-1][:k]
    return [_result(ctx["chunks"][int(i)], int(i), scores[i]) for i in top]


def hybrid_search(ctx, question, k=10, rrf_k=60):
    """Reciprocal Rank Fusion of dense and BM25 rankings."""
    fused = {}
    for search in (dense_search, bm25_search):
        for rank, r in enumerate(search(ctx, question, CANDIDATES), start=1):
            fused[r["chunk_id"]] = fused.get(r["chunk_id"], 0) + 1 / (rrf_k + rank)
    top = sorted(fused, key=fused.get, reverse=True)[:k]
    return [_result(ctx["chunks"][i], i, fused[i]) for i in top]


def hybrid_rerank_search(ctx, question, k=10):
    """Hybrid top-20, re-scored by a cross-encoder."""
    global _reranker
    if _reranker is None:
        _reranker = CrossEncoder("BAAI/bge-reranker-base", max_length=512)
    pool = hybrid_search(ctx, question, RERANK_POOL)
    scores = _reranker.predict([(question, r["text"]) for r in pool])
    order = np.argsort(scores)[::-1][:k]
    return [{**pool[i], "score": float(scores[i])} for i in order]


# every retriever is registered here; the runner loops over this dictionary
RETRIEVERS = {
    "dense": dense_search,
    "bm25": bm25_search,
    "hybrid": hybrid_search,
    "hybrid_rerank": hybrid_rerank_search,
}