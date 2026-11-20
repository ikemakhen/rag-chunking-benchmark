from pathlib import Path


def parse_text(path):
    """Parser for plain text and Markdown files."""
    return path.read_text(encoding="utf-8")


# One parser per file type. HTML and PDF parsers will be added here later.
PARSERS = {
    ".txt": parse_text,
    ".md": parse_text,
}


def load_documents(folder="data/sandbox"):
    docs = []
    for path in sorted(Path(folder).iterdir()):
        parser = PARSERS.get(path.suffix.lower())
        if parser is None:
            continue  # skip files we have no parser for (e.g. .gitkeep)
        docs.append({
            "doc_id": path.stem,
            "doc_type": path.suffix.lower().lstrip("."),
            "text": parser(path),
        })
    return docs