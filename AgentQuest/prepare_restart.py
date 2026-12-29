
import json
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO

from agent import DetectiveAgent
from tools import load_case
from memory import recall_notes


ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "evidence"

EVIDENCE.mkdir(parents=True, exist_ok=True)

# Read suspect names dynamically from the case file.
case = load_case()
suspects = case.get("suspects", [])

if not suspects:
    raise RuntimeError("No suspects found in case file.")

agent = DetectiveAgent()

question = f"""
Investigate the current case using your tools.

The suspect names were loaded dynamically from the case data:

{json.dumps(suspects)}

Follow these steps:

1. Search for the cafeteria CCTV clue to establish
   the theft time window.

2. Investigate each suspect using check_alibi.

3. Use travel_time for each suspect's location.

4. Calculate earliest arrival:
   confirmed_until + travel minutes.

5. Compare earliest arrival with the end of the theft window.

6. When the earliest arrival is after the crime window,
   save a suspect_status note saying that the suspect
   is ruled out.

7. When the earliest arrival is within the window,
   save a suspect_status note saying that the suspect
   remains a possible suspect.

8. Every saved note must include the actual alibi source,
   travel information and relevant CCTV evidence.

9. Use confidence based on the reliability of the
   records supporting the conclusion.

10. Do not accuse anyone solely because they remain
    a possible suspect.

11. Save the findings using save_note.
    Do not claim a note was saved unless the tool succeeds.

Investigate every suspect in the supplied list.
"""


print("\n========== PREPARING RESTART TEST ==========")

tool_output = StringIO()

with redirect_stdout(tool_output):
    answer = agent.ask(question)

logs = tool_output.getvalue()

print(logs)
print("\nAgent Byte:", answer)

# Save the execution proof.

(EVIDENCE / "restart_preparation.txt").write_text(
    logs + "\nAgent Byte: " + str(answer),
    encoding="utf-8"
)

# Verify saved suspect statuses.

statuses = recall_notes(kind="suspect_status")

print("\n========== SAVED SUSPECT STATUSES ==========")
print(statuses)

ruled_out = [
    note for note in statuses.get("notes", [])
    if "ruled out" in note.get("text", "").casefold()
]

print("\nSuspects ruled out:", len(ruled_out))

if len(ruled_out) < 3:
    print("WARNING: At least three ruled-out notes are required.")

else:
    print("SUCCESS: At least three suspects have been ruled out.")

print("\nRestart preparation completed.")
