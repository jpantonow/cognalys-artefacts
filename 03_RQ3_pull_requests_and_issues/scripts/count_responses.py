"""Count the RVSec pull requests that received a maintainer response.

A maintainer response is a comment, review, close or merge by someone other
than the pull request's author or a bot. Read from the collection of
November 18, 2026 (outputs/prs_reports/20261118_2258/collection.json); the
49 pull requests are those of pr_states_20261123.csv, whose states (November
23) are printed for the pull requests without a response.

Run from the repository root:
  python3 03_RQ3_pull_requests_and_issues/scripts/count_responses.py
"""
import csv
import json
from pathlib import Path

FOLDER = Path(__file__).resolve().parents[1]
COLLECTION = FOLDER / "outputs/prs_reports/20261118_2258/collection.json"
STATES = FOLDER / "pr_states_20261123.csv"


def is_bot(user):
    return bool(user) and (user.get("type") == "Bot" or user.get("login", "").endswith("[bot]"))


def other_person(user, author):
    return bool(user) and user.get("login") != author and not is_bot(user)


states = {r["pull_request"].lower(): r["state_2026_11_23"]
          for r in csv.DictReader(STATES.open(encoding="utf-8"))}
entries = {e["pr"]["html_url"].lower(): e
           for e in json.loads(COLLECTION.read_text(encoding="utf-8"))["prs"]}

with_response, without = [], []
for url, state in states.items():
    e = entries[url]
    author = e["pr"]["user"]["login"]
    answered = any(other_person(i.get("user"), author) for i in (e.get("comments") or []) + (e.get("reviews") or []))
    answered = answered or any(ev.get("event") in ("closed", "merged") and other_person(ev.get("actor"), author)
                               for ev in e.get("events") or [])
    (with_response if answered else without).append((url, state))

print(f"with a maintainer response: {len(with_response)} of {len(states)}")
print(f"without: {len(without)}")
for url, state in sorted(without):
    print(f"  {state:22} {url}")
