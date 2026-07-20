# Project 2 Report: Expense Tracker

**Track:** Python Programming — DecodeLabs Industrial Training Kit
**Batch:** 2026

## Objective
Build a script that allows a user to enter multiple expense amounts one at a time. The program accumulates these values into a running total and displays the final "Total Spent" once the user finishes entering data.

## Key Concepts Applied
- **Accumulator Pattern:** A `total` variable is initialized to `0` *before* the loop begins, then updated on each iteration using `total += new_expense`. This preserves state across iterations instead of resetting it (avoiding the "amnesia" pitfall of declaring the variable inside the loop).
- **Sentinel Value:** The loop runs with `while True` and breaks only when the user types `quit`, giving a controlled way to end continuous input without knowing the number of entries in advance.
- **Defensive Coding (Input Validation):** All input is wrapped in a `try/except ValueError` block. Since `input()` always returns a string, converting to `float` inside a try block prevents the program from crashing on non-numeric input (e.g., typing "ten" instead of "10"), and prints a friendly error instead.
- **Separation of Process and Output:** The accumulation logic runs independently of the final display step, so the total is only printed once, after the loop ends, decoupling "engine" logic from "display" logic.

## How It Works
1. The program prompts the user for an expense amount.
2. If the input is `quit`, the loop ends immediately.
3. Otherwise, the program attempts to convert the input to a number.
   - If conversion fails, it prints an error and re-prompts.
   - If the number is negative, it rejects it and re-prompts.
   - Otherwise, it adds the value to `total` and shows the running total.
4. Once the user quits, the final total is printed.

## Sample Run
```
=== Expense Tracker ===
Enter expense (or 'quit' to finish): 100
Added 100.00. Running total: 100.00

Enter expense (or 'quit' to finish): 50
Added 50.00. Running total: 150.00

Enter expense (or 'quit' to finish): ten
Invalid Data: please enter a numeric value.

Enter expense (or 'quit' to finish): quit

FINAL TOTAL: $150.00
```

## Conclusion
This task reinforces the fundamentals of stateful backend logic: maintaining a persistent value across a loop, safely handling unpredictable user input, and cleanly separating computation from output — the same core principles used in real-world financial and data-processing systems.
