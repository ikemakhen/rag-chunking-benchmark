def coverage(chunk, passage):
    """Share of the passage that the chunk covers (0 to 1)."""
    if chunk["doc_id"] != passage["doc_id"]:
        return 0.0
    inter = min(chunk["end"], passage["end"]) - max(chunk["start"], passage["start"])
    return max(0, inter) / (passage["end"] - passage["start"])


def evaluate(results, passages, k, threshold=0.5):
    """Metrics for one question. results = ranked chunks, passages = ground truth."""
    claimed = set()
    relevant = []
    first_rank = None
    for rank, chunk in enumerate(results[:k], start=1):
        new = [i for i, p in enumerate(passages)
               if i not in claimed and coverage(chunk, p) >= threshold]
        claimed.update(new)
        relevant.append(1 if new else 0)
        if new and first_rank is None:
            first_rank = rank
    return {
        "precision": sum(relevant) / k,
        "recall": len(claimed) / len(passages),
        "hit": 1 if claimed else 0,
        "mrr": 1 / first_rank if first_rank else 0.0,
    }