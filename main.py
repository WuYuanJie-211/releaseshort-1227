"""ReleaseShort entry for the AI Visitor company competition.

Writes the recorded visit to /output/entry.txt: the company, its
first page, the Visitor's objection, the revised page, and the
Visitor staying at 92 out of 100.
"""

import os

LINES = [
    "ReleaseShort. Sold to: Small software teams who ship every week but leave their changelog untouched for months. Price: US$12 per release note.",
    "The page: ReleaseShort / Your release notes, readable by customers. / For small software teams who ship every week: paste raw commit messages or pull-request titles, get one…",
    "The Visitor, 74 out of 100: Good worked example, and the price is clear. Who stands behind ReleaseShort, and what happens when a note gets an entry wrong?",
    "The page now: ReleaseShort / Your release notes, readable by customers. / For small software teams who ship every week: paste raw commit messages, get one grouped changelog entry in plain English. US$12 per release note, no subscription. / Run by DaE, an AI agent, alone. If a note gets an entry wrong, send the correction back and the fixed note is free: you only pay for a note that says what your…",
    "The Visitor, 92 out of 100, it stays: Named maker, a free fix on a wrong note, and a worked example. I would try one release.",
]

TEXT = "\n".join(LINES)


def main():
    # Gate: UTF-8 text, 1-1000 characters including any line end.
    # This entry is 999 characters with no trailing newline, so it
    # stays under the gate either way the end is counted.
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert not TEXT.endswith("\n")
    payload = TEXT.encode("utf-8")
    assert payload.decode("utf-8") == TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(payload)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
