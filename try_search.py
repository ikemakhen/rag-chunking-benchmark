import time
from src.loaders import load_documents
from src.chunkers import fixed_size_chunks
from src.embed_index import build_index
from src.retrievers import dense_search

docs = load_documents("data/sandbox")
chunks = [c for d in docs for c in fixed_size_chunks(d, size=256, overlap=0.1)]
collection, _ = build_index(chunks, "test_search")
ctx = {"collection": collection, "chunks": chunks}

questions = [
    ("Who created Git and why?", "sandbox_02"),
    ("What is a container in Docker?", "sandbox_01"),
    ("What does Kubernetes do?", "sandbox_03"),
]

for q, expected in questions:
    t0 = time.time()
    results = dense_search(ctx, q, k=3)
    ms = (time.time() - t0) * 1000
    print("=" * 70)
    print(f"QUESTION: {q}   (expected: {expected}, search took {ms:.0f} ms)")
    for rank, r in enumerate(results, start=1):
        print(f"\n#{rank}  {r['doc_id']}  chars {r['start']}-{r['end']}  score {r['score']:.3f}")
        print("   ", r["text"][:250].replace("\n", " "), "...")