"""Create a simple word-frequency report from a UTF-8 text file.

Usage:
    python word_report.py             # reads notes.txt beside this script
    python word_report.py other.txt   # reads the named file
"""
from collections import Counter
import sys
from pathlib import Path

PUNCTUATION = ".,!?;:\"()"
DEFAULT_FILE = Path(__file__).with_name("notes.txt")


def read_text(path):
    """Read and return a UTF-8 text file, or report a missing file politely."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Sorry, the file '{path}' was not found. Please check the file name and try again.")
        return None


def clean_words(text):
    """Return lowercase words with task punctuation stripped from both ends."""
    cleaned = []
    for piece in text.split():
        word = piece.lower().strip(PUNCTUATION)
        if word:
            cleaned.append(word)
    return cleaned


def top_words(words, how_many=5):
    """Return the most common words and their counts."""
    return Counter(words).most_common(how_many)


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_FILE
    print(f"Word report for {path.name}")
    text = read_text(path)
    if text is None:
        return

    line_count = len(text.splitlines())
    word_count = len(text.split())
    cleaned = clean_words(text)

    print(f"Lines: {line_count}")
    print(f"Words: {word_count}")
    print("Top 5 words:")
    for word, count in top_words(cleaned):
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()
