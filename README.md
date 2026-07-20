## Project 3: Random Password Generator

### Overview
A Python command-line tool that generates a cryptographically secure, random password based on a user-specified length. Built as part of the DecodeLabs Python Programming Industrial Training Kit (Batch 2026).

### Features
- Prompts the user for a desired password length (minimum 8 characters)
- Generates passwords using a mix of letters, digits, and punctuation
- Uses Python's `secrets` module instead of `random` for cryptographically secure randomness
- Efficient string construction via `''.join()` (avoids the O(N²) cost of repeated string concatenation)
- Validates user input and rejects invalid or too-short lengths
- Displays an estimated entropy score (in bits) to indicate password strength

### How to Run
```bash
python password_generator.py
```

### Example
### Key Concepts
- Standard library integration (`string`, `secrets`, `math`)
- Cryptographically secure randomness vs. pseudo-random generation
- Immutable strings and efficient string building
- Input validation and defensive coding
- Password entropy: `E = L × log2(R)`

### Files
- `password_generator.py` — main script
- `Project3_Report.md` — detailed write-up of the approach and concepts
