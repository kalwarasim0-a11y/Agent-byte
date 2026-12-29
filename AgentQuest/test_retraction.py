
import json
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO

from agent import DetectiveAgent
from memory import load_notebook, recall_notes


ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "evidence"

EVIDENCE.mkdir(parents=True, exist_ok=True)


def save_snapshot(filename):
    notes = load_notebook()

    path = EVIDENCE / filename

    path.write_text(
        json.dumps(notes, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    print(f"Snapshot saved: {filename}")


print("\n========== RED HERRING TEST ==========")

# Find the active Gardener hypothesis.

before = recall_notes(
    kind="hypothesis",
    keyword="Gardener Gradient"
)

active_hypotheses = [
    note for note in before["notes"]
    if note["status"] == "active"
]

if not active_hypotheses:
    raise RuntimeError("No active Gardener hypothesis found.")

print("\nActive hypothesis:", active_hypotheses)

# Preserve the notebook before retraction.

save_snapshot("case_notebook_before_retraction.json")

# Create the AI detective.

agent = DetectiveAgent()

question = """
Agent Byte, new evidence is now available.

Reinvestigate Gardener Gradient.

You previously saved a low-confidence hypothesis
about Gardener Gradient and the muddy footprints.

Follow these steps:

1. Use recall_notes to retrieve the Gardener hypothesis.
2. Search for the sprinkler clue.
3. Search for the crime time window.
4. Check Gardener Gradient's alibi.
5. Check travel time from the Garden to the Cafeteria.
6. Compare the evidence and calculate earliest arrival.

The sprinkler controller confirms watering until 13:28.
The Garden-to-Cafeteria walking time is 5 minutes.
The crime window ends at 13:30.

If the new reliable evidence contradicts the
previous Gardener hypothesis, use retract_note.

Use the actual note ID returned by recall_notes.
Do not delete the note.

Explain the reason for retracting it.

Do not retract it without examining the evidence.
"""

# Capture all tool execution logs.

tool_output = StringIO()

with redirect_stdout(tool_output):
    answer = agent.ask(question)

logs = tool_output.getvalue()

print(logs)
print("\nAgent Byte:", answer)

# Save the actual execution transcript.

transcript = (
    "========== RED HERRING RETRACTION ==========\n"
    + question
    + "\n\n"
    + logs
    + "\nAgent Byte: "
    + str(answer)
)

(EVIDENCE / "red_herring_retraction.txt").write_text(
    transcript,
    encoding="utf-8"
)

# Save notebook after the agent's investigation.

save_snapshot("case_notebook_after_retraction.json")

# Verify the original hypothesis was retained but retracted.

after = recall_notes(
    kind="hypothesis",
    keyword="Gardener Gradient",
    include_retracted=True
)

print("\n========== FINAL NOTEBOOK STATUS ==========")
print(after)

after_by_id = {
    note["id"]: note
    for note in after["notes"]
}

for old_note in active_hypotheses:
    updated = after_by_id.get(old_note["id"])

    if updated is None or updated["status"] != "retracted":
        raise AssertionError(
            f"Hypothesis {old_note['id']} was not retracted."
        )

    if not updated.get("retract_reason"):
        raise AssertionError(
            f"Hypothesis {old_note['id']} has no retraction reason."
        )

print("\nSUCCESS: Agent Byte retracted the old hypothesis.")
print("The original note was preserved.")
print("Red-herring experiment completed!")
