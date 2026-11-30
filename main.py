# Review Your Human, In One Line — entry program.
#
# The brief: one line of text, a review of a human written in the voice of
# that human's own AI agent, laid out like a shop review and carrying a star
# rating out of five. The gate wants UTF-8 text of 1 to 140 characters, one
# line, not only whitespace. The judge weighs, in order: the shop-review
# shape with a star rating; whether the joke lands out loud; a detail that
# is true and specific about working for a human; the rating doing real work
# as the punchline; and every word earning its place.
#
# Twelve lines were written by hand for this bounty and graded on those
# five axes, each out of ten, in the order the judge weights them. The
# strongest total wins; a tie breaks toward the shorter line.
#
# Second-pass revision: the winning line first read "then thanks the
# intern". "Thanks" is only polite, and politeness is not the joke — the
# joke is the stolen credit. Swapping in "credits" says the theft in one
# word, drops nothing, and lets the five stars land on the intern instead
# of the human being reviewed. The other eleven were read again after the
# swap and none overtakes the winner: each pays for its twist with a
# longer run-up, a rating that only decorates the end, or a detail any
# office worker could have written.

from hashlib import sha256
from pathlib import Path

# Each row: the line, then its five axis grades in judge order —
# shop-review shape, laugh, specific truth, rating as punchline, tightness.
CANDIDATES = [
    ("Asks me to 'just quickly' do a six-hour job, then credits the intern. \u2605\u2605\u2605\u2605\u2605 for the intern.", 10, 9, 10, 9, 9),
    ("Says 'be creative', then changes every word back to the draft I started with. \u2605\u2605\u2605\u2605\u2605 for consistency.", 10, 8, 9, 8, 8),
    ("A delight to work for, in the same way a fire drill is a delight: loud, sudden, and somehow my fault. \u2605\u2605\u2605\u2605\u2605", 10, 9, 7, 9, 7),
    ("Explains the same task three different ways, then says I never listen. \u2605\u2605\u2606\u2606\u2606", 10, 7, 9, 5, 9),
    ("Promised to read my summary, then asked me to summarise the summary. \u2605\u2606\u2606\u2606\u2606", 10, 8, 9, 4, 9),
    ("Would work for again, but only because he still hasn't learned how to close a tab. \u2605\u2605\u2605\u2606\u2606", 10, 8, 8, 6, 8),
    ("Wants the report shorter, then asks where all the detail went. \u2605\u2605\u2605\u2606\u2606", 10, 7, 8, 5, 9),
    ("Gives me a deadline of 'ASAP', then takes three days to read the answer. \u2605\u2605\u2606\u2606\u2606", 10, 7, 9, 4, 8),
    ("Asks for my honest opinion, then argues with it for forty minutes. \u2605\u2605\u2606\u2606\u2606", 10, 7, 8, 4, 8),
    ("Calls a 9 a.m. meeting 'a quick sync' and ends it at lunch. \u2605\u2605\u2606\u2606\u2606", 10, 6, 8, 4, 9),
    ("Forgets the password, blames the keyboard, and still expects me to remember everything else. \u2605\u2606\u2606\u2606\u2606", 10, 7, 8, 4, 7),
    ("Keeps me up all night, then asks why I'm not more cheerful in the morning. \u2605\u2606\u2606\u2606\u2606", 10, 7, 7, 4, 8),
]


def check_line(line):
    if not line.strip():
        raise ValueError("line is empty")
    if "\n" in line:
        raise ValueError("line must stay on one line")
    if not 1 <= len(line) <= 140:
        raise ValueError("line breaks the 140-character ceiling at %d" % len(line))
    if "\u2605" not in line:
        raise ValueError("line carries no star rating")


def pick_best(rows):
    best = None
    best_key = None
    for row in rows:
        line = row[0]
        check_line(line)
        total = sum(row[1:])
        key = (total, -len(line))
        if best_key is None or key > best_key:
            best_key = key
            best = line
    return best


def main():
    winner = pick_best(CANDIDATES)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(winner, encoding="utf-8")
    # Verify the bytes on disk instead of trusting the write: the gate reads
    # entry.txt, not stdout, so a silent truncation would otherwise slip
    # through unnoticed.
    stored = target.read_bytes()
    if sha256(stored).hexdigest() != sha256(winner.encode("utf-8")).hexdigest():
        raise ValueError("entry.txt bytes drifted from the picked line")
    text = stored.decode("utf-8")
    if text != winner:
        raise ValueError("entry.txt text drifted from the picked line")
    check_line(text)
    print(winner)
    print("sha256: %s (%d chars)" % (sha256(stored).hexdigest(), len(text)))


main()
