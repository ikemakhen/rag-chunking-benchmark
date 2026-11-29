import re
import numpy as np
from transformers import AutoTokenizer
from src.embed_index import model

tokenizer = AutoTokenizer.from_pretrained("BAAI/bge-base-en-v1.5")


def _ntok(text, s, e):
    """Number of tokens in text[s:e]."""
    return len(tokenizer(text[s:e], add_special_tokens=False)["input_ids"])


def _make(doc, s, e):
    return {"doc_id": doc["doc_id"], "doc_type": doc["doc_type"],
            "start": s, "end": e, "text": doc["text"][s:e]}


# ---------------------------------------------------------------- fixed-size
def fixed_size_chunks(doc, size=256, overlap=0.1):
    text = doc["text"]
    offsets = tokenizer(text, add_special_tokens=False,
                        return_offsets_mapping=True)["offset_mapping"]
    step = max(1, int(size * (1 - overlap)))
    chunks = []
    for i in range(0, len(offsets), step):
        window = offsets[i:i + size]
        chunks.append(_make(doc, window[0][0], window[-1][1]))
        if i + size >= len(offsets):
            break
    return chunks


# ----------------------------------------------------------------- recursive
# separators from coarse to fine; each piece ends where a match ends
SEPARATORS = [
    r"\n+(?=={2,})",        # newlines before a heading like "== History =="
    r"\n\n+",               # paragraph break
    r"\n",                  # line break
    r"(?<=[.!?])\s+",       # sentence end
    r"\s+",                 # word boundary
]


def _hard_cut(text, s, e, size):
    offs = tokenizer(text[s:e], add_special_tokens=False,
                     return_offsets_mapping=True)["offset_mapping"]
    bounds = [s] + [s + offs[i][0] for i in range(size, len(offs), size)] + [e]
    return list(zip(bounds, bounds[1:]))


def _pieces(text, s, e, level, size):
    """Split text[s:e] into contiguous pieces of at most `size` tokens,
    using the coarsest separator that works."""
    if _ntok(text, s, e) <= size:
        return [(s, e)]
    if level == len(SEPARATORS):
        return _hard_cut(text, s, e, size)
    cuts = [s + m.end() for m in re.finditer(SEPARATORS[level], text[s:e])]
    cuts = [c for c in cuts if s < c < e]
    if not cuts:
        return _pieces(text, s, e, level + 1, size)
    bounds = [s] + cuts + [e]
    out = []
    for a, b in zip(bounds, bounds[1:]):
        out.extend(_pieces(text, a, b, level + 1, size))
    return out


def recursive_chunks(doc, size=256, overlap=0.1):
    text = doc["text"]
    pieces = _pieces(text, 0, len(text), 0, size)
    tok = {p: _ntok(text, *p) for p in pieces}
    overlap_tokens = int(size * overlap)

    chunks, cur, cur_tok = [], [], 0
    for p in pieces:
        t = tok[p]
        if cur and cur_tok + t > size:
            chunks.append(_make(doc, cur[0][0], cur[-1][1]))
            # the next chunk starts with the last whole pieces (the overlap)
            keep, kt = [], 0
            for q in reversed(cur):
                if kt + tok[q] > overlap_tokens:
                    break
                keep.insert(0, q)
                kt += tok[q]
            if kt + t > size:
                keep, kt = [], 0
            cur, cur_tok = keep, kt
        cur.append(p)
        cur_tok += t
    if cur:
        chunks.append(_make(doc, cur[0][0], cur[-1][1]))
    return chunks


# ------------------------------------------------------------------ semantic
SEM_PERCENTILE = 90    # a boundary is a breakpoint if its distance is in the top 10%
SEM_MIN_TOKENS = 64    # avoid tiny fragments: no breakpoint before this size


def _sentence_spans(text):
    cuts = sorted({m.end() for m in re.finditer(r"(?<=[.!?])\s+|\n+", text)})
    bounds = [0] + [c for c in cuts if 0 < c < len(text)] + [len(text)]
    merged = []
    for a, b in zip(bounds, bounds[1:]):
        if merged and not text[a:b].strip():
            merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))
    return merged


def semantic_chunks(doc, size=256, overlap=0.0):
    """Start a new chunk where the meaning changes between two sentences.
    `size` is the maximum chunk size; `overlap` is not used."""
    text = doc["text"]
    spans = _sentence_spans(text)
    if len(spans) < 2:
        return [_make(doc, 0, len(text))]

    embs = model.encode([text[a:b].strip() for a, b in spans],
                        normalize_embeddings=True, batch_size=64)
    dist = 1 - (embs[:-1] * embs[1:]).sum(axis=1)   # distance to the next sentence
    threshold = np.percentile(dist, SEM_PERCENTILE)
    toks = [_ntok(text, a, b) for a, b in spans]

    chunks, cur, cur_tok = [], [], 0
    for i, (a, b) in enumerate(spans):
        too_big = cur and cur_tok + toks[i] > size
        topic_change = cur and cur_tok >= SEM_MIN_TOKENS and dist[i - 1] > threshold
        if too_big or topic_change:
            chunks.append(_make(doc, cur[0][0], cur[-1][1]))
            cur, cur_tok = [], 0
        cur.append((a, b))
        cur_tok += toks[i]
    if cur:
        chunks.append(_make(doc, cur[0][0], cur[-1][1]))
    return chunks


# every chunker is registered here; the runner loops over this dictionary
CHUNKERS = {
    "fixed": fixed_size_chunks,
    "recursive": recursive_chunks,
    "semantic": semantic_chunks,
}