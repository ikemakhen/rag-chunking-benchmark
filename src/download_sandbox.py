import requests
from pathlib import Path

TITLES = ["Docker (software)", "Git", "Kubernetes", "Python (programming language)", "Linux"]
OUT = Path("data/sandbox")
OUT.mkdir(parents=True, exist_ok=True)

for i, title in enumerate(TITLES, start=1):
    r = requests.get(
        "https://en.wikipedia.org/w/api.php",
        params={"action": "query", "prop": "extracts", "explaintext": 1,
                "titles": title, "format": "json", "redirects": 1},
        headers={"User-Agent": "rag-chunking-benchmark/0.1 (student project)"},
    )
    page = next(iter(r.json()["query"]["pages"].values()))
    path = OUT / f"sandbox_{i:02d}.txt"
    path.write_text(page["extract"], encoding="utf-8")
    print(path.name, title, len(page["extract"]), "characters")