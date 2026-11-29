"""Option A (docs/preregistro_opcao_a_20261116.md, "Juízes: só cartões novos"): v3 scores for the cards that have
none, SP2 r3-r4 (OP was dropped by the dated deviation of 2026-11-17; TP r1-r4, SP2 r1-r2 and C already have v3
scores in phase2_v3_k3[_patch]/).

judge.py phase2 would rescore a whole unit once its card set changes (the output is keyed by the unit's card
hashes), overwriting the scores the earlier cards already have. This script instead sends, per unit and judge, a
session with only the unit's new cards, with judge.py's own prompt builders (prompt_phase2 / prompt_phase2_patch),
schemas, post-checks, executor and answer key (JUDGE_READING=v3 -> gabarito_v3.json), and writes to
phase2_v3_k3_sp2r34[_patch]/<judge>/<unit>.json. Declared difference: the new cards are scored beside each other,
not beside the unit's other cards.

Run (WSL, venv): JUDGE_READING=v3 ARMS_TAG=k3 [JUDGE_VIEW=patch] python judge_option_a_new.py [--dry-run]
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import judge as J  # noqa: E402

C = J.C
NEW = {("SP2", 3), ("SP2", 4)}
assert J.READING == "v3", "run with JUDGE_READING=v3"
assert J.C.ARMS_TAG == "k3", "run with ARMS_TAG=k3"


def main():
    dry = "--dry-run" in sys.argv
    cards, key = J.current_cards(require_lint=True)
    salt = C.seed_info()["salt"]
    gabs = J.load(J.GAB_FINAL)
    patch = J.VIEW == "patch"
    outdir = HERE / ("phase2_v3_k3_sp2r34" + ("_patch" if patch else ""))
    tasks, summary = [], []
    for unit_id, unit in C.units().items():
        gab = gabs[unit_id]
        assert gab.get("fixed_by_user"), unit_id
        unit_cards = [c for c in cards["cards"] if c["unit"] == unit_id and c["judged"]
                      and (key["cards"][c["card_id"]]["arm"], key["cards"][c["card_id"]]["replica"]) in NEW]
        if patch:
            unit_cards = [c for c in unit_cards if c["deliverable"] == "PR"]
        if not unit_cards:
            continue
        summary.append((unit_id, len(unit_cards)))
        for judge in J.JUDGES:
            if patch:
                prompt, order = J.prompt_phase2_patch(unit, gab, unit_cards, judge, salt)
            else:
                prompt, order = J.prompt_phase2(unit, gab, unit_cards, judge, salt)
            shas = {c["card_id"]: c["sha256"] for c in unit_cards}
            out = outdir / judge / f"{unit_id}.json"
            if out.is_file() and J.load(out).get("card_sha256") == shas:
                continue
            record = {"unit": unit_id, "phase": "phase2", "order": order, "card_sha256": shas, "gabarito": gab,
                      "cards_file_sha256": cards["sha256"], "option_a_new_cards": sorted(f"{a}_r{r}" for a, r in NEW)}
            if patch:
                record["view"] = "patch"
            tasks.append(J.Task(judge, "phase2", f"optA_sp2r34_{unit_id}", prompt,
                                (J.schema_phase2_patch if patch else J.schema_phase2)(list(shas)), unit, "repo", out,
                                post=J.post_phase2_patch if patch else J.post_phase2,
                                extra={"record": record,
                                       "deliverables": {c["card_id"]: c["deliverable"] for c in unit_cards}}))
    J.log(f"option A new cards ({'patch' if patch else 'author'} view): {sum(n for _, n in summary)} card(s) in "
          f"{len(summary)} unit(s); {len(tasks)} task(s) to run")
    if dry:
        for t in tasks:
            J.log(f"  would run {t.judge}/{t.name}: {len(t.prompt)} chars")
        return 0
    return J.execute(tasks, allow_concurrent=True)


if __name__ == "__main__":
    sys.exit(main())
