from analyzer import analyze_prompt
from scorer import score_prompt
from improver import improve_prompt
from history import save_history, view_history

def main():
    while True:
        print("\n--- AI Prompt Quality Analyzer & Improver ---")
        print("1. Analyze a Prompt")
        print("2. View Prompt History")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            user_prompt = input("\nEnter your prompt:\n")

            analysis = analyze_prompt(user_prompt)
            score, feedback = score_prompt(analysis)
            improved = improve_prompt(user_prompt, analysis)

            print(f"\nPrompt Quality Score: {score}/100")

            if feedback:
                print("\nSuggestions to Improve:")
                for f in feedback:
                    print(f"- {f}")

            print("\n--- Prompt Analysis ---")
            for k, v in analysis.items():
                print(f"{k}: {'Present' if v else 'Missing'}")

            print(f"\nPrompt Quality Score: {score}/100")

            print("\n--- Improved Prompt ---")
            print(improved)

            save_history(user_prompt, score, improved)

        elif choice == "2":
            view_history()

        elif choice == "3":
            print("Exiting project. Thank you!")
            break

        else:
            print("Invalid choice. Try again.") ;

if __name__ == "__main__":
    main()
