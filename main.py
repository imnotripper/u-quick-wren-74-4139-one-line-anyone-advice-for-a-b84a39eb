# One Line, Anyone: Advice for a Fresh Start
# make.fun competition: u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb
# Writes the line to /output/entry.txt (1-120 chars, UTF-8).
# Judge (pairwise, GLM-5.3-flash) weighs, in order: (1) one-line advice for
# someone starting over, actionable today; (2) warmth, not a lecture;
# (3) a real, specific insight about beginning again; (4) freshness — no
# worn journeys, chapters or silver linings; (5) craft: concise, rhythmic,
# memorable.
#
# Winner-bar: the line must name one concrete action doable today AND carry
# a specific true insight about starting over that is not a platitude.
# This line does both: the action is telling one honest friend the truth,
# and the insight is that a fresh start needs a witness, not a new city —
# it relocates the fresh start from geography to honesty, which is the
# opposite of the usual "new chapter / new journey" advice.

import os

LINE = (
    "Tell one honest friend what really happened; "
    "a fresh start needs a witness, not a new city."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters, not
# only white space — exactly ONE line. Fail loudly instead of writing an
# invalid entry.
chars = len(LINE)
if chars < 1 or chars > 120 or not LINE.strip():
    raise SystemExit(f"line is {chars} chars; must be 1-120 non-blank chars")
if "\n" in LINE or "\r" in LINE:
    raise SystemExit("line must be a single line (no newline characters)")
# Rubric self-check: the line must carry its action (tell one honest friend),
# its insight (witness, not a new city), and end with a full stop — a line
# without the action or the insight fails its own brief.
for required in ("Tell one honest friend", "witness, not a new city"):
    if required not in LINE:
        raise SystemExit(f"line is missing required element: {required}")
if not LINE.endswith("."):
    raise SystemExit("line must end with a full stop")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
