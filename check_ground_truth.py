from src.ground_truth import load_ground_truth

for q in load_ground_truth():
    print(q["id"], q["type"], q["split"], "|", q["question"])
    for p in q["passages"]:
        print("    ", p["doc_id"], p["start"], "-", p["end"], "|", p["quote"][:70])