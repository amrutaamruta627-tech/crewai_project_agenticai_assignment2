from crew import run_research


def main():

    print("\n======================================")
    print(" CREWAI RESEARCHER-WRITER-REVIEWER")
    print("======================================\n")

    # Get research topic from user
    topic = input("Enter your research topic: ").strip()

    # Validate topic
    if not topic:
        print("\nError: Research topic cannot be empty.")
        return

    print("\nStarting the AI research team...")
    print("Researcher -> Writer -> Reviewer\n")

    try:
        # Execute the complete workflow
        result = run_research(topic)

        # Display final report
        print("\n========== FINAL REVIEWED REPORT ==========\n")
        print(result)

        # Save report
        with open("final_report.md", "w", encoding="utf-8") as file:
            file.write(str(result))

        print("\nReport saved as final_report.md")

    except Exception as error:
        print("\nAn error occurred while running the workflow.")
        print(f"Details: {error}")


if __name__ == "__main__":
    main()