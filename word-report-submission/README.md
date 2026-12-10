# Word Report

A small Python 3 program that reads a UTF-8 text file, reports its line and whitespace-separated word counts, and displays the five most common words after lowercasing and stripping the task's punctuation characters from both ends.

## Requirements

- Python 3.10 or newer
- No third-party packages (uses only the Python standard library)

## Run

From this folder:

```bash
python word_report.py
```

This reads `notes.txt` beside the script. To read another file:

```bash
python word_report.py another-file.txt
```

## Tests and evidence

- `output_notes.txt` contains the report generated from the supplied fictional `notes.txt`.
- `output_missing_file.txt` contains the result of running the program with `no-such-file.txt`; the program prints a friendly message rather than a traceback.

## Implementation notes

- The file is opened in a `with` block using `encoding="utf-8"`.
- Line count uses `splitlines()`; word count uses `split()` so whitespace separates words.
- Frequency counting uses `collections.Counter`.
- Each word is lowercased and stripped with the supplied `PUNCTUATION` constant. Empty cleaned pieces are skipped.

## What I changed and learned

I completed the TODOs in the starter script: UTF-8 file reading, missing-file handling, word cleaning, frequency counting, and report printing. I learned that normalizing case and punctuation before counting makes variants such as `Library:` and `library` count as the same word.
