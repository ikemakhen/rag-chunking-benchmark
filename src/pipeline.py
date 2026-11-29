import time
from rank_bm25 import BM25Okapi
from src.embed_index import build_index
from src.retrievers import tokenize


def build_context(chunks, name):
    """Build the Chroma index and the BM25 index for one chunking setup."""
    collection, embed_time = build_index(chunks, name)
    t0 = time.perf_counter()
    bm25 = BM25Okapi([tokenize(c["text"]) for c in chunks])
    return {"collection": collection, "chunks": chunks, "bm25": bm25,
            "embed_time": embed_time, "bm25_time": time.perf_counter() - t0}