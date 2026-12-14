from src.metrics import evaluate

P = [{"doc_id": "d", "start": 100, "end": 200}]


def chunk(doc, s, e):
    return {"doc_id": doc, "start": s, "end": e}


def test_found_at_rank_3():
    r = [chunk("d", 0, 50), chunk("d", 300, 400), chunk("d", 90, 210)]
    m = evaluate(r, P, k=3)
    assert m["hit"] == 1 and m["recall"] == 1
    assert abs(m["mrr"] - 1 / 3) < 1e-9
    assert abs(m["precision"] - 1 / 3) < 1e-9


def test_overlapping_duplicate_not_counted_twice():
    r = [chunk("d", 90, 210), chunk("d", 100, 300)]
    m = evaluate(r, P, k=2)
    assert m["precision"] == 0.5 and m["recall"] == 1


def test_partial_coverage_is_not_relevant():
    m = evaluate([chunk("d", 100, 130)], P, k=1)    # covers only 30%
    assert m["hit"] == 0 and m["mrr"] == 0


def test_two_passages_one_found():
    two = P + [{"doc_id": "d", "start": 500, "end": 600}]
    m = evaluate([chunk("d", 90, 210)], two, k=1)
    assert m["recall"] == 0.5


def test_wrong_document():
    m = evaluate([chunk("x", 100, 200)], P, k=1)
    assert m["hit"] == 0