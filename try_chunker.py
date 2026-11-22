from src.loaders import load_documents
from src.chunkers import fixed_size_chunks

doc = load_documents("data/sandbox")[1]          # the Git article
chunks = fixed_size_chunks(doc, size=256, overlap=0.1)

print("Chunks:", len(chunks))
print("Positions match original text:",
      all(doc["text"][c["start"]:c["end"]] == c["text"] for c in chunks))
print()
print("END of chunk 1:  ...", chunks[0]["text"][-150:])
print()
print("START of chunk 2:", chunks[1]["text"][:150], "...")