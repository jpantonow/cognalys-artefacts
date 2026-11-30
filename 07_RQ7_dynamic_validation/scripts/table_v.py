"""Print Table V of the paper (RQ7) from results_prs.json and the November 23 states.

Run from the repository root:  python3 07_RQ7_dynamic_validation/scripts/table_v.py
"""
import collections
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "07_RQ7_dynamic_validation/outputs/dynamic_validation_20261114/results_prs.json"
STATES = ROOT / "03_RQ3_pull_requests_and_issues/pr_states_20261123.csv"
COLS = ["Corr.", "Not corr.", "Tests", "Not verif.", "Incon.", "Not run"]
ROWS = {"incorporated": "Incorporated", "closed by maintainer": "Closed", "open": "Open"}


def column(label):
    """Table V column of a label of results_prs.json (field status)."""
    if label.startswith(("corrigido", "já validado")):
        return "Corr."
    if label.startswith("não corrigido"):
        return "Not corr."
    if label.startswith("sem mudança de produção"):
        return "Tests"
    if label.startswith("não verificável"):
        return "Not verif."
    if label.startswith("inconclusivo"):
        return "Incon."
    if label in ("não compilou", "excluído"):
        return "Not run"
    if label == "base não reproduz":
        return "Base does not reproduce"
    raise ValueError(label)


prs = json.loads(RESULTS.read_text(encoding="utf-8"))["prs"]
state = {r["pull_request"].lower(): r["state_2026_11_23"]
         for r in csv.DictReader(STATES.open(encoding="utf-8"))}
table = collections.Counter()
for pr in prs:
    table[(ROWS[state[pr["pr_url"].lower()]], column(pr["status"]))] += 1

print("| | " + " | ".join(COLS) + " | Total |")
for row in ROWS.values():
    cells = [table[(row, c)] for c in COLS]
    print(f"| {row} | " + " | ".join(map(str, cells)) + f" | {sum(cells)} |")
totals = [sum(table[(r, c)] for r in ROWS.values()) for c in COLS]
print("| Total | " + " | ".join(map(str, totals)) + f" | {sum(totals)} |")
