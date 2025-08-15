# File Handling & Exception Handling Assignment (Python)

This beginner-friendly repo contains a complete solution and walkthrough for the assignment:

- **File Read & Write Challenge:** Read a file, perform a simple modification, and write the result to a new file.
- **Error Handling Lab:** Prompt the user for a filename and demonstrate handling errors (file not found, permissions, decode errors).

## Files in this repo
- `file_handling_assignment.py` — interactive script with both challenges and clear prompts.
- `file_handling_walkthrough.ipynb` — a notebook demonstrating the functions programmatically (no interactive input).
- `sample.txt` — a sample text file you can use for testing.
- `README.md` — this file.
- `.gitignore` — common ignores.

## Quick run (interactive)
1. Unzip the folder and open a terminal in the `file-handling-assignment` folder.
2. Run:
```
python file_handling_assignment.py
```
3. Follow the menu prompts. Try option `1` (Read & Write Challenge) and option `2` (Error Handling Lab).

## What to submit
1. Create a GitHub repo (e.g., `file-handling-assignment`). Upload all files in this folder.
2. Submit the GitHub repo link to your instructor.

---

## What to screenshot for submission
- The GitHub repository page showing the files.
- Terminal output showing you ran both features (one where you write a modified file, and one demonstrating the error handling behavior).

---

## Short explanation of the key concepts used
- **Opening files**: `with open(filename, "r", encoding="utf-8") as f:` safely opens and closes files.
- **Reading/Writing**: `f.read()`, `f.readlines()`, `f.write(...)`.
- **Exception handling**: `try/except` to catch `FileNotFoundError`, `PermissionError`, and `UnicodeDecodeError` and handle them gracefully.
- **Validation**: Re-prompt the user when input is invalid or file isn't found.

Good luck — if you want I can also upload the repo to your GitHub if you give me the link/permission, or prepare a screenshot-ready README tailored to your instructor's grading rubric.
