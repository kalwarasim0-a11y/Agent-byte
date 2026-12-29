
from agent import DetectiveAgent


def main():
    print("\n===================================")
    print("       AGENT BYTE - AI DETECTIVE")
    print("===================================")
    print("Your AI detective is ready!")
    print("Type 'exit' to close the investigation.")
    print("-----------------------------------")

    detective = DetectiveAgent()

    while True:
        try:
            question = input("\nYou: ").strip()

            if question.lower() in ["exit", "quit"]:
                print("\nAgent Byte: Investigation paused. Goodbye!")
                break

            if not question:
                continue

            print("\nAgent Byte is investigating...")

            answer = detective.ask(question)

            print("\nAgent Byte:", answer)

        except KeyboardInterrupt:
            print("\n\nInvestigation stopped.")
            break

        except Exception as error:
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()
