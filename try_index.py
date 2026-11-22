from src.loaders import load_documents
from src.chunkers import fixed_size_chunks
from src.embed_index import build_index

docs = load_documents("data/sandbox")
chunks = [c for d in docs for c in fixed_size_chunks(d, size=256, overlap=0.1)]

collection, seconds = build_index(chunks, "test_fixed_256_10")

print("Chunks created:", len(chunks))
print("Chunks stored in Chroma:", collection.count())
print("Indexing time:", round(seconds, 1), "seconds")