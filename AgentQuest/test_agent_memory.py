
from agent import DetectiveAgent
from memory import recall_notes

print("\n========== AGENT MEMORY TEST ==========")

agent = DetectiveAgent()

question = """
Investigate the muddy footprints found beside the cafeteria counter.

First, search the case file for the footprints clue.

For this preliminary investigation, do not check the
gardener's alibi, travel time or sprinkler records yet.

The medium-reliability forensic evidence makes
Gardener Gradient a possible suspect.

Save this as an unverified hypothesis using:

kind = hypothesis
text = Gardener Gradient may be connected to the
      muddy footprints found beside the counter.
source = Forensic swab - Clue C2
confidence = 0.4

This is only a preliminary hypothesis, not a proven fact.
"""

answer = agent.ask(question)

print("\nAgent Byte:", answer)

print("\n========== SAVED HYPOTHESES ==========")

notes = recall_notes(
    kind="hypothesis",
    keyword="Gardener Gradient"
)

print(notes)

print("\n========== TEST COMPLETED ==========")
