from app.orchestrator import run_debate


def main():
    print("ArguGen - Multi-Agent Debate System")
    question = input("\nEnter a debate question: ").strip()

    if not question:
        print("Question cannot be empty.")
        return

    result = run_debate(question)

    print("\n" + "=" * 80)
    print("QUESTION")
    print("=" * 80)
    print(result["question"])

    print("\n" + "=" * 80)
    print("PRO AGENT")
    print("=" * 80)
    print(result["pro"])

    print("\n" + "=" * 80)
    print("CON AGENT")
    print("=" * 80)
    print(result["con"])

    print("\n" + "=" * 80)
    print("JUDGE")
    print("=" * 80)
    print(result["final"])

    print("\n" + "=" * 80)
    print("PRO REBUTTAL")
    print("=" * 80)
    print(result["pro_rebuttal"])

    print("\n" + "=" * 80)
    print("CON REBUTTAL")
    print("=" * 80)
    print(result["con_rebuttal"])

if __name__ == "__main__":
    main()