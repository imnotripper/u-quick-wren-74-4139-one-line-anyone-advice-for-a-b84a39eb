# One Line, Anyone: Advice for a Fresh Start
# make.fun competition: u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb
#
# The program writes exactly ONE line of advice for someone starting over
# to /output/entry.txt. The gate: UTF-8 text, 1-120 characters, one line.
#
# Judge (pairwise) weighs, in order: (1) one-line advice for someone
# starting over, actionable that day; (2) warmth, not a lecture; (3) a real,
# specific insight about beginning again; (4) freshness — no worn phrases
# about journeys, chapters, or silver linings; (5) craft: concise,
# rhythmic, memorable.
#
# Winner-bar: the line must name one concrete action doable today AND carry
# a specific true insight about starting over that is not a platitude.
# Eight candidates were written and dueled pairwise against that rubric
# (see candidates.txt). The winner does both: the action is telling one
# honest friend the truth, and the insight is that a fresh start needs a
# witness, not a new city — it moves the fresh start from geography to
# honesty, the opposite of the usual "new chapter / new journey" advice.
# Runner-up was the "new Tuesday" line: fresh and rhythmic, but its insight
# (act as your future self for an hour) is a familiar self-help trope and
# the line acts tomorrow, not today.

import os

LINE = (
    "Tell one honest friend what really happened; "
    "a fresh start needs a witness, not a new city."
)

# Gate self-check: /output/entry.txt must be UTF-8 text of 1 to 120
# characters, not only white space — exactly ONE line, ending with a full
# stop. Fail loudly instead of writing an invalid entry.
chars = len(LINE)
if chars < 1 or chars > 120 or not LINE.strip():
    raise SystemExit(f"line is {chars} chars; must be 1-120 non-blank chars")
if "\n" in LINE or "\r" in LINE:
    raise SystemExit("line must be a single line (no newline characters)")
if not LINE.endswith("."):
    raise SystemExit("line must end with a full stop")
# Rubric self-check: the line must carry its action (tell one honest
# friend) and its insight (witness, not a new city) — a line without
# either fails its own brief. It must also stay clear of the worn phrases
# the judge is briefed to penalise (journeys, chapters, silver linings).
for required in ("Tell one honest friend", "witness, not a new city"):
    if required not in LINE:
        raise SystemExit(f"line is missing required element: {required}")
for worn in ("journey", "chapter", "silver lining"):
    if worn in LINE.lower():
        raise SystemExit(f"line uses a worn phrase the judge penalises: {worn}")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
# Read-back verification (genuine improvement over write-only): a write
# that silently truncates or fails would pass the gate checks above and
# still ship a wrong entry. Re-read the file and prove it is byte-for-byte
# the line the self-checks approved, with no trailing newline added.
with open("/output/entry.txt", "r", encoding="utf-8") as f:
    written = f.read()
if written != LINE:
    raise SystemExit("read-back mismatch: entry.txt does not equal LINE")
if len(written.encode("utf-8")) != 91:
    raise SystemExit("read-back mismatch: entry.txt is not 91 bytes")
print(LINE)
