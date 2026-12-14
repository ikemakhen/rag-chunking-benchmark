import json
from src.loaders import load_documents


def load_ground_truth(path="data/sandbox_ground_truth.json", folder="data/sandbox"):
    """Read the questions and turn every quote into character positions."""
    texts = {d["doc_id"]: d["text"] for d in load_documents(folder)}
    questions = json.load(open(path, encoding="utf-8"))
    for q in questions:
        for p in q["passages"]:
            text = texts[p["doc_id"]]
            n = text.count(p["quote"])
            if n != 1:
                raise ValueError(f'{q["id"]}: quote found {n} times in '
                                 f'{p["doc_id"]}: "{p["quote"][:60]}"')
            p["start"] = text.find(p["quote"])
            p["end"] = p["start"] + len(p["quote"])
    return questions