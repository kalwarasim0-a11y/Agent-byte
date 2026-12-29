
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from agent import DetectiveAgent


QUESTIONS = [
    "Check Prof. Pixel's alibi.",
    "So, is he still a suspect?",
    "Who have we ruled out so far?"
]


def run_experiment(name, use_memory):

    detective = DetectiveAgent(
        use_memory=use_memory,
        memory_limit=30
    )

    transcript = []

    print(f"\n========== {name} ==========")

    for question in QUESTIONS:

        print(f"\nYou: {question}")
        transcript.append(f"\nYou: {question}")

        tool_output = StringIO()

        with redirect_stdout(tool_output):
            answer = detective.ask(question)

        tool_log = tool_output.getvalue()

        if tool_log:
            print(tool_log, end="")
            transcript.append(tool_log)

        print("\nAgent Byte:", answer)

        transcript.append(f"\nAgent Byte: {answer}")

    if use_memory:
        transcript.append(
            f"\nStored memory messages: {detective.memory.count()}"
        )

    filename = (
        "goldfish_after_memory.txt"
        if use_memory
        else "goldfish_before_memory.txt"
    )

    output_folder = Path(__file__).resolve().parent / "evidence"
    output_folder.mkdir(parents=True, exist_ok=True)

    output_file = output_folder / filename

    output_file.write_text(
        "\n".join(transcript),
        encoding="utf-8"
    )

    print(f"\nTranscript saved: {output_file}")


if __name__ == "__main__":

    run_experiment(
        "BEFORE MEMORY",
        use_memory=False
    )

    run_experiment(
        "AFTER MEMORY",
        use_memory=True
    )

    print("\nGOLDFISH TEST COMPLETED!")
