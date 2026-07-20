## Project 2: Expense Tracker

### Overview
A Python command-line tool that continuously accepts expense amounts from the user and accumulates them into a running total. Built as part of the DecodeLabs Python Programming Industrial Training Kit (Batch 2026).

### Features
- Accepts an unlimited number of expense entries in a loop
- Accumulates all entries into a running total using the accumulator pattern
- Uses a sentinel value (`quit`) to let the user end input at any time
- Validates input with `try/except` so non-numeric entries don't crash the program
- Rejects negative expense amounts
- Displays the final total once the user finishes

### How to Run
```bash
python expense_tracker.py
```

### Example### Key Concepts
- Accumulator pattern (`total += new_expense`)
- State initialized outside the loop so it persists across iterations
- Sentinel values for graceful loop termination
- Defensive coding / input validation
- Separation of processing logic from output display

### Files
- `expense_tracker.py` — main script
- `Project2_Report.md` — detailed write-up of the approach and concepts
