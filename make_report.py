import json
from collections import defaultdict
from pathlib import Path

records = [json.loads(l) for l in open("results/retrievals.jsonl", encoding="utf-8")]
out = Path("results/report")
out.mkdir(parents=True, exist_ok=True)


def combo(r):
    return f'{r["chunker"]}_{r["size"]}_{int(r["overlap"] * 100)}__{r["retriever"]}'


def expected_ranks(r):
    return [x["rank"] for x in r["results"] if x["doc_id"] == r["expected_doc"]]


# 1) one file per combination: chunks returned per file type, document and question
groups = defaultdict(list)
for r in records:
    groups[combo(r)].append(r)

for key, recs in groups.items():
    lines = [f"# {key}", ""]
    by_type = defaultdict(list)
    for r in recs:
        by_type[r["expected_type"]].append(r)
    for dtype, rs in sorted(by_type.items()):
        lines += [f"## File type: {dtype}", ""]
        for r in sorted(rs, key=lambda x: (x["expected_doc"], x["question_id"])):
            lines.append(f'### {r["expected_doc"]} - {r["question_id"]}: {r["question"]}')
            lines.append(f"Expected document found at ranks: {expected_ranks(r) or 'not in Top-10'}")
            lines.append("")
            for x in r["results"]:
                first_k = next(k for k in (1, 3, 5, 10) if x["rank"] <= k)
                tag = "expected doc" if x["doc_id"] == r["expected_doc"] else "other doc"
                lines.append(f'- **#{x["rank"]}** [Top-{first_k}] {x["doc_id"]} '
                             f'chars {x["start"]}-{x["end"]} score {x["score"]:.3f} ({tag})')
                lines.append("  > " + x["text"][:300].replace("\n", " ") + " ...")
            lines.append("")
    (out / f"{key}.md").write_text("\n".join(lines), encoding="utf-8")

# 2) one comparison file: all methods side by side for each question
by_q = defaultdict(list)
for r in records:
    by_q[(r["expected_type"], r["expected_doc"], r["question_id"], r["question"])].append(r)

lines = ["# All methods compared, per question", ""]
for (dtype, doc, qid, q), rs in sorted(by_q.items()):
    lines += [f"## [{dtype}] {doc} - {qid}: {q}", "",
              "| Combination | Expected doc at ranks | Top-1 chunk |", "|---|---|---|"]
    for r in rs:
        top1 = r["results"][0]
        lines.append(f'| {combo(r)} | {expected_ranks(r) or "-"} | '
                     f'{top1["doc_id"]} {top1["start"]}-{top1["end"]} |')
    lines.append("")
(out / "compare.md").write_text("\n".join(lines), encoding="utf-8")

# 3) index
index = ["# Top-K reports", "", "- [compare.md](compare.md): all methods side by side", ""]
index += [f"- [{k}]({k}.md)" for k in sorted(groups)]
(out / "README.md").write_text("\n".join(index), encoding="utf-8")
print("Reports written to", out, "-", len(groups), "combinations")