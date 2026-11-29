import datetime

def run_monday_review():
    """
    Simulates the 20-minute Monday review process described in the article.
    This routine helps solo entrepreneurs stay focused and prevent drifting.
    """
    print("--- 20-Minute Monday Review ---")
    print("Let's set your week up for success and prevent drifting.")
    print(f"Today is: {datetime.date.today().strftime('%A, %B %d, %Y')}\n")

    # --- Part 1: Reviewing the Past Week (Approx. 10 minutes) ---
    print("PART 1: REVIEWING THE PAST WEEK (approx. 10 minutes)")
    print("Reflect on the previous week to learn and adapt.")
    print("-" * 40)

    # Article concept: Evaluate past performance against goals
    well = input("1. What went well last week? (Achievements, successes, positive outcomes)\n> ")
    not_well = input("\n2. What didn't go so well? (Challenges, setbacks, areas for improvement)\n> ")
    learned = input("\n3. What did you learn or discover? (Insights, new knowledge)\n> ")
    achieved_goal = input("\n4. Did you achieve your main goal from last week? (Yes/No/Partially)\n> ")

    print("\n--- Past Week Summary ---")
    print(f"Went well: {well if well else 'N/A'}")
    print(f"Didn't go well: {not_well if not_well else 'N/A'}")
    print(f"Learned: {learned if learned else 'N/A'}")
    print(f"Achieved last week's goal: {achieved_goal if achieved_goal else 'N/A'}")
    print("-" * 40)

    # --- Part 2: Planning the Upcoming Week (Approx. 10 minutes) ---
    print("\nPART 2: PLANNING THE UPCOMING WEEK (approx. 10 minutes)")
    print("Define clear objectives and tasks to stay on track strategically.")
    print("-" * 40)

    # Article concept: Set a single, most important goal to prevent focus loss
    main_goal = input("1. What is the *single most important goal* for THIS week? (Focus on impact)\n> ")
    top_tasks = []
    print("\n2. What are the top 3-5 tasks to achieve this goal? (Be specific)")
    for i in range(1, 6):
        task = input(f"   Task {i} (or press Enter to skip): ")
        if task:
            top_tasks.append(task)
        else:
            break

    obstacles = input("\n3. What potential obstacles might arise, and how can you mitigate them?\n> ")
    measure_success = input("\n4. How will you measure success for this week's main goal?\n> ")

    print("\n--- Upcoming Week Plan ---")
    print(f"Main Goal: {main_goal if main_goal else 'N/A'}")
    print("Top Tasks:")
    if top_tasks:
        for i, task in enumerate(top_tasks):
            print(f"  - {task}")
    else:
        print("  No specific tasks listed.")
    print(f"Potential Obstacles & Mitigation: {obstacles if obstacles else 'N/A'}")
    print(f"Measure of Success: {measure_success if measure_success else 'N/A'}")
    print("-" * 40)

    print("\n--- Review Complete! ---")
    # Article concept: Reinforce commitment and strategic alignment
    print("You've completed your 20-minute review. By taking this time, you've:")
    print(" - Reflected on your progress and learned from the past.")
    print(" - Defined a clear, strategic focus for the upcoming week.")
    print(" - Set yourself up to avoid drifting and achieve your most important goals.")
    print("Stay focused and have a productive week!")

if __name__ == "__main__":
    run_monday_review()
