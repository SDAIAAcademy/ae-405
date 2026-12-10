# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scipy>=1.14", "statsmodels>=0.14", "httpx>=0.28"]
# ///
# %% [markdown]
# # Setup check
#
# Run this once before Day 1. It imports every library the labs use, reads one data file of each day, and says
# whether a hosted model is configured. No lab needs a model key: without one, Labs 3.2 and 4.2 use a scripted
# stand-in and say so.

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ae-405.git"
    if not Path("/content/ae-405").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ae-405"], check=True)
    os.chdir("/content/ae-405/labs")
else:
    while not Path("_tools").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

# %%
import importlib

missing = []
for lib in ["numpy", "pandas", "scipy", "statsmodels", "httpx"]:
    try:
        m = importlib.import_module(lib)
        print(f"✅ {lib} {getattr(m, '__version__', '')}")
    except ImportError:
        missing.append(lib)
        print(f"❌ {lib} is missing")
print("Python", sys.version.split()[0])

# %%
import wadi as W

for rel in ["inventory/team_survey.json", "logs/rafid_items.csv", "benchmark/slice40.jsonl",
            "monitoring/traces_sampled.jsonl"]:
    W.check((W.DATA / rel).exists(), f"data file {rel}")
print("Hosted model:", f"{W.MODEL} through OpenRouter" if W.hosted() else "none (Labs 3.2 and 4.2 use the stand-in)")
print("Quick mode:", W.QUICK)
W.check(not missing, "every library imports")
