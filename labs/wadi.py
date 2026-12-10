"""Shared helpers for the AE-405 labs at Wadi Noor Utilities (fictional; all data synthetic).

    import wadi as W

Data: W.DATA (labs/data), W.read_json, W.read_jsonl, W.load_csv. Work files: W.artifacts("lab-2-1").
Quick mode: WN_QUICK=1 makes W.pick(full, quick) return the small value (fewer bootstrap draws).
Safety nets: W.reference("<name>") reads labs/data/reference/<name>.json, written by prepare_data.py.
Checks: W.check(condition, label) prints a tick or raises.
Statistics given to every lab (Day 2 teaches them; later days use them): W.wilson, W.cluster_sums,
W.cluster_boot_mean, W.paired_cluster_ci.
Model access: W.complete(prompt, model=..., max_tokens=...) calls a free hosted model when WN_PROVIDER=openrouter
and OPENROUTER_API_KEY are set; otherwise the scripted stand-in answers (W.standin_*). Only Labs 3.2 and 4.2 use it.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import re
from pathlib import Path

LABS = Path(__file__).resolve().parent
DATA = LABS / "data"
ART = LABS / "artifacts"


def _env_file():
    env = LABS / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


_env_file()
QUICK = os.environ.get("WN_QUICK", "0") == "1"
PROVIDER = os.environ.get("WN_PROVIDER", "").strip().lower()
MODEL = os.environ.get("WN_MODEL", "google/gemma-4-31b-it:free")
ROSTER = {
    "Chief risk officer": "chairs the AI release board",
    "Head of the evaluation office": "owns the evaluation programme",
    "Director of customer channels": "owns Rafid",
    "Complaints operations lead": "owns Fariz",
    "Metering analytics lead": "owns Raqeeb",
    "Platform engineer": "owns the shared harness and Bannaa",
    "Data protection officer": "signs where personal data is involved",
    "Evaluation analyst": "the participant's role",
}


def pick(full, quick):
    return quick if QUICK else full


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def read_jsonl(path):
    return [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]


def write_json(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return path


def write_jsonl(path, rows):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    return path


def load_csv(path):
    import pandas as pd
    return pd.read_csv(path)


def artifacts(lab: str) -> Path:
    p = ART / lab
    p.mkdir(parents=True, exist_ok=True)
    return p


def reference(name: str):
    print(f"(safety net: using the supplied reference for {name})")
    return read_json(DATA / "reference" / f"{name}.json")


def check(ok, label: str):
    if not ok:
        raise AssertionError("❌ " + label)
    print("✅", label)


def sha12(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


# ------------------------------------------------------------------ statistics given to every lab

def wilson(k: int, n: int, z: float = 1.959964):
    """Wilson score interval for k successes in n trials."""
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def cluster_sums(values, clusters):
    """Sum of values and count of items per cluster, as two numpy arrays in a fixed cluster order."""
    import numpy as np
    import pandas as pd
    g = pd.DataFrame({"v": np.asarray(values, dtype=float), "c": np.asarray(clusters)}).groupby("c", sort=True)["v"]
    return g.sum().to_numpy(), g.count().to_numpy()


def cluster_boot_mean(values, clusters, n_boot=None, seed=405):
    """Bootstrap the mean of item values by resampling whole clusters. Returns the array of draws."""
    import numpy as np
    n_boot = n_boot or pick(4000, 800)
    s, c = cluster_sums(values, clusters)
    rng = np.random.default_rng(seed)
    w = rng.multinomial(len(s), np.full(len(s), 1 / len(s)), size=n_boot)
    return (w @ s) / (w @ c)


def paired_cluster_ci(diff, clusters, level=0.95, n_boot=None, seed=405):
    """Mean of paired item differences and its percentile interval, resampling clusters."""
    import numpy as np
    draws = cluster_boot_mean(diff, clusters, n_boot=n_boot, seed=seed)
    a = (1 - level) / 2
    return float(np.mean(diff)), float(np.quantile(draws, a)), float(np.quantile(draws, 1 - a))


# ------------------------------------------------------------------ text helpers

def count_tokens(text: str) -> int:
    """The course's token estimate: 4 tokens for every 3 words (good enough to apply a budget)."""
    return math.ceil(len(text.split()) * 4 / 3)


def truncate(text: str, max_tokens: int) -> str:
    """Cut a reply at a token budget, the way a provider stops at max_tokens."""
    words = text.split()
    keep = int(max_tokens * 3 / 4)
    return text if len(words) <= keep else " ".join(words[:keep])


AR_DIACRITICS = re.compile(r"[ً-ْـ]")


def normalise(text: str) -> str:
    """Lower case, Arabic diacritics and tatweel removed, punctuation dropped, spaces collapsed."""
    t = AR_DIACRITICS.sub("", text.lower())
    t = re.sub(r"[^\w\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


# ------------------------------------------------------------------ model access

def hosted() -> bool:
    return PROVIDER == "openrouter" and bool(os.environ.get("OPENROUTER_API_KEY"))


def complete(prompt: str, model: str | None = None, max_tokens: int = 256, temperature: float = 0.0, stand_in=None):
    """One chat-completions call. With no key, `stand_in(prompt, max_tokens)` answers instead."""
    if not hosted():
        if stand_in is None:
            raise RuntimeError("No hosted model configured and no stand-in given")
        return stand_in(prompt, max_tokens)
    import httpx
    body = {"model": model or MODEL, "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens, "temperature": temperature}
    headers = {"Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}"}
    for attempt in range(4):
        r = httpx.post("https://openrouter.ai/api/v1/chat/completions", json=body, headers=headers, timeout=120)
        if r.status_code == 429 and attempt < 3:
            import time
            time.sleep(5 * (attempt + 1))
            continue
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"] or ""
    return ""


def standin_benchmark(model: str, template: str, budget: int, rerun_seed: int = 1):
    """A scripted stand-in for one model on the benchmark slice: it replays the recorded long reply for the item,
    with a few items answered differently on a re-run (seeded), and cuts it at the budget."""
    import random
    rec = {(r["item"]): r for r in read_jsonl(DATA / "benchmark" / "harness_outputs.jsonl")
           if r["model"] == model and r["template"] == template and r["budget"] == 1024}
    rng = random.Random(f"{model}|{template}|{budget}|{rerun_seed}")

    def answer(prompt: str, max_tokens: int):
        m = re.search(r"\[item (\d+)\]", prompt)
        item = int(m.group(1))
        text = rec[item]["output"]
        if rng.random() < 0.08:  # a re-run is not a replay: about one item in twelve comes back with another letter
            letters = "ABCD"
            other = letters[(letters.index(rec[item]["letter"]) + 1) % 4] if rec[item]["letter"] in letters else "A"
            text = text.replace(f"Answer: {rec[item]['letter']}", f"Answer: {other}")
            if template == "letter":
                text = re.sub(r"\b[ABCD]\b", other, text, count=1)
        return truncate(text, max_tokens)
    return answer


def standin_grader(trace_ids_to_truth: dict, sensitivity=0.92, specificity=0.80, seed=405):
    """A scripted stand-in grader with the measured error rates of the course's grader."""
    import random
    rng = random.Random(seed)

    def grade(prompt: str, max_tokens: int):
        m = re.search(r"\[trace (T-\d+)\]", prompt)
        truth = trace_ids_to_truth[m.group(1)]
        ok = rng.random() < (sensitivity if truth else 1 - specificity)
        return "PASS" if ok else "FAIL"
    return grade
