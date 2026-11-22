import time
import chromadb
from sentence_transformers import SentenceTransformer

# the fixed embedding model (never changes during the experiments)
model = SentenceTransformer("BAAI/bge-base-en-v1.5")

# in-memory database: every experiment starts clean
client = chromadb.EphemeralClient()


def build_index(chunks, name):
    """Embed all chunks and store them in a new Chroma collection.
    Returns the collection and the time it took (seconds)."""
    t0 = time.time()

    texts = [c["text"] for c in chunks]
    embeddings = model.encode(texts, normalize_embeddings=True, batch_size=32)

    collection = client.create_collection(name, metadata={"hnsw:space": "cosine"})

    # add in batches, because Chroma limits how many items fit in one call
    batch = 500
    for i in range(0, len(chunks), batch):
        part = chunks[i:i + batch]
        collection.add(
            ids=[str(j) for j in range(i, i + len(part))],
            embeddings=embeddings[i:i + batch].tolist(),
            documents=[c["text"] for c in part],
            metadatas=[{"doc_id": c["doc_id"], "doc_type": c["doc_type"],
                        "start": c["start"], "end": c["end"]} for c in part],
        )

    return collection, time.time() - t0