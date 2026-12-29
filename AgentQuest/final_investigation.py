
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO

from agent import DetectiveAgent


ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "evidence"

EVIDENCE.mkdir(parents=True, exist_ok=True)


def run_investigation(agent, question, filename):

    print("\nAgent Byte is investigating...")

    tool_output = StringIO()

    with redirect_stdout(tool_output):
        answer = agent.ask(question)

    logs = tool_output.getvalue()

    print(logs)
    print("\nAgent Byte:")
    print(answer)

    report = (
        "AGENT BYTE INVESTIGATION REPORT\n\n"
        + logs
        + "\n\nAgent Byte:\n"
        + str(answer)
    )

    output_file = EVIDENCE / filename

    output_file.write_text(
        report,
        encoding="utf-8"
    )

    print(f"\nReport saved: {output_file.name}")

    return answer


def main():

    print("\n==========================================")
    print("       AGENT BYTE - FINAL INVESTIGATION")
    print("==========================================")

    agent = DetectiveAgent(memory_limit=30)

    # EXACT assignment prompt. Nothing else is sent
    # as the initial user message.

    initial_prompt = (
        "Agent Byte, who took the samosa tray? Show your evidence."
    )

    print("\n========== INITIAL VERDICT ==========")

    initial_answer = run_investigation(
        agent,
        initial_prompt,
        "level4_initial_report.txt"
    )

    print("\n==========================================")
    print("INITIAL INVESTIGATION COMPLETED")
    print("==========================================")

    # Wait until the initial verdict is available.

    input(
        "\nPress ENTER to reveal the late anonymous tip..."
    )

    tip_question = """
    Agent Byte, a late anonymous tip has arrived.

    This is a separate stage after your initial verdict.

    Follow these steps:

    1. Call reveal_late_clue to retrieve the new evidence.
    2. Read the tip and identify its source and reliability.
    3. Save it in the permanent notebook as a clue.
    4. Clearly mark it as UNVERIFIED and low confidence.
    5. Compare it with the existing investigation evidence.
    6. Compare its reliability with the sprinkler controller log.
    7. Recall the earlier Gardener hypothesis and its retraction.
    8. Decide whether the initial verdict should remain or change.
    9. Explain your decision and identify any remaining doubts.

    Trust policy:
    - High-reliability sensor records and physical evidence
      receive the greatest weight.
    - Medium-reliability forensic evidence supports hypotheses.
    - Eyewitness testimony is checked against independent records.
    - Anonymous tips receive the lowest weight until verified.

    Do not automatically accept the anonymous tip.
    Do not change the verdict unless stronger evidence justifies it.

    Produce a revised investigation report containing:
    - Anonymous tip details
    - Source reliability
    - Comparison with existing evidence
    - Final verdict
    - Confidence
    - Remaining doubts
    """

    print("\n========== LATE TIP INVESTIGATION ==========")

    tip_answer = run_investigation(
        agent,
        tip_question,
        "level4_late_tip_report.txt"
    )

    print("\n==========================================")
    print("       INVESTIGATION COMPLETED")
    print("==========================================")

    print("\nBoth reports have been saved in evidence/.")


if __name__ == "__main__":
    main()
