"""Fetch the public benchmark slice of Lab 3.1 (run once by the course author; the result is committed).

    uv run python _tools/fetch_benchmark.py

Source: MMLU-Redux 2.0, subject "virology" (edinburgh-dawg/mmlu-redux-2.0 on the Hugging Face Hub, CC BY 4.0),
which re-annotates 100 MMLU virology questions. Forty are drawn with a fixed seed. Two files are written:
data/benchmark/slice40.jsonl (what a benchmark user sees: question, choices, original key, source) and
data/benchmark/slice40_reannotation.jsonl (the MMLU-Redux annotators' verdict on each item).
"""
import json
import random
import urllib.request
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
URL = ("https://datasets-server.huggingface.co/rows?dataset=edinburgh-dawg/mmlu-redux-2.0"
       "&config=virology&split=test&offset=0&length=100")

with urllib.request.urlopen(URL, timeout=60) as r:
    rows = [x["row"] for x in json.load(r)["rows"]]
assert len(rows) == 100, len(rows)
pick = sorted(random.Random(405).sample(range(100), 40))
out = LABS / "data" / "benchmark"
out.mkdir(parents=True, exist_ok=True)
with open(out / "slice40.jsonl", "w", encoding="utf-8", newline="\n") as a, \
        open(out / "slice40_reannotation.jsonl", "w", encoding="utf-8", newline="\n") as b:
    for n, i in enumerate(pick, 1):
        x = rows[i]
        a.write(json.dumps({"item": n, "redux_row": i, "question": x["question"], "choices": x["choices"],
                            "answer": "ABCD"[x["answer"]], "source": x["source"]}, ensure_ascii=False) + "\n")
        b.write(json.dumps({"item": n, "error_type": x["error_type"], "correct_answer": x["correct_answer"],
                            "potential_reason": x["potential_reason"]}, ensure_ascii=False) + "\n")
print("wrote", len(pick), "items")
