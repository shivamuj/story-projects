"""Count words in a script and estimate narration time.

Usage:
    python word_counter.py script.txt
    python word_counter.py            # then paste text and press Ctrl-D (Ctrl-Z on Windows)
"""

import sys

WORDS_PER_MINUTE = 140


def count_words(text):
    return len(text.split())


def estimate_minutes(word_count, words_per_minute=WORDS_PER_MINUTE):
    return word_count / words_per_minute


def main(argv):
    if len(argv) > 1:
        with open(argv[1], encoding="utf-8") as script_file:
            text = script_file.read()
    else:
        print("Paste your script text, then press Ctrl-D (Ctrl-Z on Windows):")
        text = sys.stdin.read()

    words = count_words(text)
    minutes = estimate_minutes(words)
    print(f"Words: {words}")
    print(f"Estimated narration time: {minutes:.2f} minutes at {WORDS_PER_MINUTE} words per minute")


if __name__ == "__main__":
    main(sys.argv)
