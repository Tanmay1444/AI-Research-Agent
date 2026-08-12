from agents.research_agent import research_agent


topic = input("Enter research topic: ").strip()


if not topic:
    print("Please enter a research topic.")
else:

    try:

        result = research_agent(topic)

        print("\n" + "=" * 60)
        print("AI RESEARCH REPORT")
        print("=" * 60)

        print(result)

        # Save research report
        with open("research_report.md", "w", encoding="utf-8") as file:
            file.write(result)

        print("\n" + "=" * 60)
        print("Research report saved successfully!")
        print("File: research_report.md")
        print("=" * 60)

    except Exception as e:

        print("\nSomething went wrong!")
        print("Error:", e)