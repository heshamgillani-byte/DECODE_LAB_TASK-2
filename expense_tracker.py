"""
Project 2: Expense Tracker
DecodeLabs Industrial Training Kit - Python Programming

Goal: Continuously accept expense amounts from the user, accumulate
them into a running total, and display the final amount spent.

Key concepts demonstrated:
- Accumulator pattern (total = total + new_expense)
- State initialized OUTSIDE the loop (not reset each iteration)
- Sentinel value ('quit') to gracefully break the loop
- Defensive coding with try/except to handle invalid (non-numeric) input
"""

def main():
    total = 0  # Accumulator initialized once, before the loop (state/memory)

    print("=== Expense Tracker ===")
    print("Enter an expense amount to add it to your total.")
    print("Type 'quit' at any time to stop and see your total.\n")

    while True:
        user_input = input("Enter expense (or 'quit' to finish): ").strip()

        # Sentinel value check - the kill switch
        if user_input.lower() == "quit":
            break

        # Defensive coding - the digital poka-yoke
        try:
            expense = float(user_input)
            if expense < 0:
                print("Invalid Data: expense cannot be negative. Try again.\n")
                continue
        except ValueError:
            print("Invalid Data: please enter a numeric value.\n")
            continue

        total += expense  # Accumulator pattern - state(new) = state(old) + input
        print(f"Added {expense:.2f}. Running total: {total:.2f}\n")

    # Output phase - decoupled from the processing logic above
    print(f"\nFINAL TOTAL: ${total:.2f}")


if __name__ == "__main__":
    main()
