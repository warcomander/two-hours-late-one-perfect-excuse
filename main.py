"""Two Hours Late, One Perfect Excuse.

Writes one short text message to /output/entry.txt: the excuse a person
fires off to their boss after waking up two hours late. The joke splits
the sleeper in two -- the 7 a.m. self who negotiated "five more minutes"
and the later self who has to cover that liar's shift, again.
"""

import os

# The message, kept under the 25-word limit (21 words).
MESSAGE = (
    "Sorry, two hours late. My 7 a.m. self promised 'five more minutes'; "
    "he's a liar, and I'm covering his shift again."
)


def word_count(text):
    """Count whitespace-separated words, the way the brief counts them."""
    return len(text.split())


def main():
    # Gate conditions: under 25 words and inside the 1-180 character window.
    assert word_count(MESSAGE) < 25, word_count(MESSAGE)
    assert 1 <= len(MESSAGE) <= 180, len(MESSAGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
