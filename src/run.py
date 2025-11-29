import sys
from src.orchestrator.main_orchestrator import Orchestrator


def main():
    if len(sys.argv) > 1:
        query = sys.argv[1]
    else:
        query = "Analyze ROAS drop in last 7 days"

    orchestrator = Orchestrator()
    orchestrator.run(query)

    print("✅ Agentic pipeline executed successfully.")


if __name__ == "__main__":
    main()
