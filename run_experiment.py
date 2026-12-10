import json
import sys
import time
from pathlib import Path

import pandas as pd

from src.loaders import load_documents
from src.chunkers import CHUNKERS
from src.pipeline import build_context
from src.retrievers import RETRIEVERS
from src.retrieval_log import append_log

K = 10
FULL = "full" in sys.argv
USE_RERANK = "rerank" in sys.argv          # the reranker is optional, off by default
SIZES = [256, 512, 1024] if FULL else [512]
OVERLAPS = [0.0, 0.2] if FULL else [0.0]

LOG = "results/retrievals.jsonl"
Path(LOG).unlink(missing_ok=True)

docs = load_documents("data/sandbox")
types = {d["doc_id"]: d["doc_type"] for d in docs}
questions = json.load(open("data/sandbox_questions.json", encoding="utf-8"))
rows = []

for cname, chunker in CHUNKERS.items():
    # the semantic chunker has no overlap, so only one overlap value is run
    overlaps = [0.0] if cname == "semantic" else OVERLAPS
    for size in SIZES:
        for overlap in overlaps:
            config = f"{cname}_{size}_{int(overlap * 100)}"

            t0 = time.perf_counter()
            chunks = [c for d in docs for c in chunker(d, size, overlap)]
            chunk_time = time.perf_counter() - t0      # includes sentence embedding for semantic
            ctx = build_context(chunks, config)
            vector_mb = len(chunks) * 768 * 4 / 1e6
            chars = sum(c["end"] - c["start"] for c in chunks)
            print(f"{config}: {len(chunks)} chunks, chunking {chunk_time:.1f}s, "
                  f"embedding {ctx['embed_time']:.1f}s")

            for rname, retriever in RETRIEVERS.items():
                if rname == "hybrid_rerank" and not USE_RERANK:
                    continue
                retriever(ctx, questions[0]["question"], 3)   # warm-up, not timed
                times = []
                for q in questions:
                    t1 = time.perf_counter()
                    results = retriever(ctx, q["question"], K)
                    times.append((time.perf_counter() - t1) * 1000)
                    append_log({
                        "chunker": cname, "retriever": rname, "size": size,
                        "overlap": overlap, "question_id": q["id"],
                        "question": q["question"], "expected_doc": q["doc_id"],
                        "expected_type": types[q["doc_id"]],
                        "results": [{"rank": i + 1, **r} for i, r in enumerate(results)],
                    })
                rows.append({
                    "config": config, "retriever": rname, "n_chunks": len(chunks),
                    "chunk_chars_total": chars, "vector_mb": round(vector_mb, 2),
                    "chunk_time_s": round(chunk_time, 2),
                    "embed_time_s": round(ctx["embed_time"], 2),
                    "bm25_time_s": round(ctx["bm25_time"], 3),
                    "avg_query_ms": round(sum(times) / len(times), 1),
                })

df = pd.DataFrame(rows)
df.to_csv("results/config_summary.csv", index=False)
print()
print(df[["config", "retriever", "n_chunks", "chunk_time_s",
          "embed_time_s", "avg_query_ms"]].to_string(index=False))
print("\nLog:", LOG, "| Efficiency table: results/config_summary.csv")