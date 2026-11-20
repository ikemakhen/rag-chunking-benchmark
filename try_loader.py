from src.loaders import load_documents

docs = load_documents("data/sandbox")
for d in docs:
    print(d["doc_id"], d["doc_type"], len(d["text"]))