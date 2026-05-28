from src.agent import ResearchAgent


def main():
    print("Agentic Research Assistant")
    print("Type a research question. Type 'exit' to stop.\n")

    while True:
        query = input("Query: ").strip()
        if query.lower() in {"exit", "quit"}:
            break
        if not query:
            continue

        agent = ResearchAgent()
        result = agent.run(query)

        print("\nPlan:", " -> ".join(result["plan"]))
        print("\nSteps:")
        for step in result["steps"]:
            print(f"- {step['step']} using {step['tool']}")
        print("\nFinal Answer:")
        print(result["answer"])
        print("-" * 60)


if __name__ == "__main__":
    main()
