"""Capstone starter: paired intervals by slice and a criteria verdict for one release candidate.

Usage (from labs/):
    uv run python capstone/starter.py data/capstone_panel/candidate_items.csv --criteria data/release/criteria_rafid_v2.json

Input: one row per graded sample, with columns item_id, doc, language, group, config (baseline or candidate),
sample, passed (0 or 1), and optionally cost_sar. The criteria file has the shape of criteria_rafid_v2.json.
Everything here is a starting point: replace it with your own analysis, and keep what you use.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd


def paired_cluster_ci(diff: pd.Series, clusters: pd.Series, n_boot: int = 4000, seed: int = 405):
    """Mean paired difference and its 95% percentile interval, resampling clusters (documents)."""
    df = pd.DataFrame({"d": diff.to_numpy(), "c": clusters.to_numpy()})
    sums = df.groupby("c").d.agg(["sum", "size"])
    s, n = sums["sum"].to_numpy(), sums["size"].to_numpy()
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(s), size=(n_boot, len(s)))
    draws = s[idx].sum(axis=1) / n[idx].sum(axis=1)
    return float(df.d.mean()), float(np.quantile(draws, 0.025)), float(np.quantile(draws, 0.975))


def item_differences(items: pd.DataFrame) -> pd.DataFrame:
    """Item means over samples for each configuration, and candidate minus baseline."""
    w = items.pivot_table(index=["item_id", "doc", "language", "group"], columns="config", values="passed",
                          aggfunc="mean").reset_index()
    w["d"] = w["candidate"] - w["baseline"]
    return w


def results(w: pd.DataFrame, n_boot: int) -> pd.DataFrame:
    slices = {"All": w}
    for lang in sorted(w.language.unique()):
        slices[lang] = w[w.language == lang]
    for (lang, grp), g in w.groupby(["language", "group"]):
        slices[f"{lang}/{grp}"] = g
    rows = []
    for name, g in slices.items():
        est, lo, hi = paired_cluster_ci(g.d, g.doc, n_boot=n_boot)
        rows.append({"slice": name, "items": len(g), "est": est, "lo": lo, "hi": hi})
    return pd.DataFrame(rows).set_index("slice")


def verdict(res: pd.DataFrame, criteria: dict) -> dict:
    """Blocking non-inferiority checks on named slices; the advisory check on language x group slices."""
    name = {"all": "All"}
    out = {}
    for c in criteria["blocking"]:
        sl = name.get(c["slice"], c["slice"])
        out[c["id"]] = bool(res.loc[sl, "lo"] > -c["margin"])
    flags = []
    for c in criteria.get("advisory", []):
        groups = res.loc[[i for i in res.index if "/" in i]]
        flags += [s for s, r in groups.iterrows() if r["items"] >= 40 and r.est < 0 and r.lo < -c["margin"]]
    out["advisory_flags"] = flags
    blocking_ok = all(v for k, v in out.items() if k != "advisory_flags")
    out["decision"] = "blocked" if not blocking_ok else "ship with conditions" if flags else "ship"
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("items", type=Path)
    ap.add_argument("--criteria", type=Path, required=True)
    ap.add_argument("--n-boot", type=int, default=4000)
    args = ap.parse_args()
    items = pd.read_csv(args.items)
    criteria = json.loads(args.criteria.read_text(encoding="utf-8"))
    w = item_differences(items)
    res = results(w, args.n_boot)
    print(f"{len(w)} items, {w.doc.nunique()} documents, "
          f"{int(items.groupby(['item_id', 'config']).size().max())} samples per item and configuration")
    print((res[["est", "lo", "hi"]] * 100).round(1).join(res["items"]).to_string())
    if "cost_sar" in items:
        g = items.groupby("config").agg(pass_rate=("passed", "mean"), cost=("cost_sar", "mean"))
        g["cost_per_success"] = g.cost / g.pass_rate
        print(g.round(4).to_string())
    print(json.dumps(verdict(res, criteria), indent=1))


if __name__ == "__main__":
    main()
