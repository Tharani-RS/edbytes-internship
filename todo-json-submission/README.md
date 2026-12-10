# JSON To-Do List

A small command-line to-do list written in Python 3.10+ using only the standard library.

## Files

- `todo.py` — command-line application.
- `tasks.json` — saved sample tasks. The last task was added and marked complete during the recorded session.
- `session.txt` — text transcript showing list, add, done, validation errors, and the missing-file test.

## Run it

Open a terminal in this folder and run:

```bash
python todo.py list
python todo.py add Plan a weekend study timetable
python todo.py done 4
python todo.py list
```

Use `python todo.py done 2` to complete task 2. Task numbers start at 1.

## Commands

- `python todo.py list` — display all tasks (`[ ]` open, `[x]` completed).
- `python todo.py add <title>` — add a task. The title may contain spaces.
- `python todo.py done <number>` — mark a task complete.

The program loads `tasks.json` when it starts and writes the updated list after each successful add or completion. If `tasks.json` is absent, it starts with an empty list.

## Validation and testing

Blank titles, non-numeric task numbers, and numbers outside the current task range are rejected with clear messages. `session.txt` records those checks and the test where `tasks.json` was renamed before running `list`.

## What I changed and learned

I completed the starter TODOs by implementing JSON loading and saving, the three commands, and input validation. I learned that writing the task list to JSON after each change lets the program preserve its state between separate runs. A missing data file can be handled by returning an empty list rather than allowing the program to fail.
