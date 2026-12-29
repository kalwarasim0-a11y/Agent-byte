
import json
from pathlib import Path

from memory import (
    save_note,
    recall_notes,
    retract_note,
    load_notebook
)


ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "evidence"

EVIDENCE.mkdir(parents=True, exist_ok=True)


def save_snapshot(filename):
    """Save a copy of the notebook for assignment evidence."""

    notes = load_notebook()

    path = EVIDENCE / filename

    path.write_text(
        json.dumps(notes, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print(f"Snapshot saved: {path.name}")


print("\n========== NOTEBOOK TESTING ==========\n")


# TEST 1: SAVE A HYPOTHESIS

print("TEST 1: SAVE NOTE")

result = save_note(
    kind="hypothesis",
    text="Gardener Gradient may be involved because muddy footprints were found.",
    source="Forensic swab - Clue C2",
    confidence=0.4
)

print(result)

if "error" in result:
    raise RuntimeError(result["error"])

note_id = result["note"]["id"]


# TEST 2: RECALL NOTES

print("\nTEST 2: RECALL NOTE")

result = recall_notes(
    kind="hypothesis",
    keyword="Gardener Gradient"
)

print(result)

assert any(
    note["id"] == note_id
    for note in result["notes"]
)

print("Hypothesis successfully recalled!")


# TEST 3: SAVE BEFORE RETRACTION

print("\nTEST 3: SAVE NOTEBOOK BEFORE RETRACTION")

save_snapshot("case_notebook_before_retraction.json")


# TEST 4: RETRACT OLD HYPOTHESIS

print("\nTEST 4: RETRACT NOTE")

reason = (
    "Stronger evidence contradicts the hypothesis. "
    "The sprinkler controller confirms watering until "
    "13:28. Garden travel time is 5 minutes, so the "
    "earliest arrival is 13:33, after the 13:30 "
    "theft window ended."
)

result = retract_note(note_id, reason)

print(result)

assert result.get("note", {}).get("status") == "retracted"


# TEST 5: SAVE AFTER RETRACTION

print("\nTEST 5: SAVE NOTEBOOK AFTER RETRACTION")

save_snapshot("case_notebook_after_retraction.json")


# TEST 6: VERIFY RETRACTED NOTE STILL EXISTS

print("\nTEST 6: VERIFY AUDIT HISTORY")

result = recall_notes(
    keyword="Gardener Gradient",
    include_retracted=True
)

print(result)

assert any(
    note["id"] == note_id
    and note["status"] == "retracted"
    and note["retract_reason"] == reason
    for note in result["notes"]
)

print("\nALL NOTEBOOK TESTS PASSED!")
