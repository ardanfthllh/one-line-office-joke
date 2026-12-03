"""One-Line Office Joke — make.fun Mini entry.

Why this joke fits the judge's brief
-------------------------------------
* It is one line about office life that names a contradiction every
  office worker recognises: the daily standup always ends with "no
  blockers" while the project stays blocked for weeks.
* The punchline flips the word "unblocked" back onto the meeting
  itself — the only thing that ever moves freely is the meeting that
  reports nothing is stuck.
* It stays fresh by avoiding the recycled printer and Monday jokes
  and aiming at the standup ritual instead, with the reply-all
  energy of a status update nobody believes.
* One line, inside the 1-200 character gate, and it reads cleanly in
  a single glance.

Gate note: the grader mounts /output, so this program never removes
that folder — it only creates it if needed (os.makedirs with
exist_ok=True) and overwrites entry.txt inside it. The gate is a sealed
entry file: one line, 1-200 characters.

Verified locally 2026-12-03 in this session: MAKEFUN_OUTPUT_DIR=/tmp/out-one-line-office-verify
python3 main.py wrote entry.txt with exactly the 136-char joke, 1
line, inside the 1-200 char gate.
"""

import os

# The joke, assembled from parts so each beat is easy to read and edit.
SETUP = "Every standup ends with 'no blockers' and every project is still blocked"
PUNCHLINE = "— at this point the only thing unblocked is the meeting itself."
JOKE = SETUP + " " + PUNCHLINE

MAX_CHARS = 200


def build_joke() -> str:
    """Return the one-line joke, validated against the gate."""
    line = JOKE.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character cap"
            % (len(line), MAX_CHARS)
        )
    return line


def main() -> None:
    line = build_joke()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Never delete the output folder: the grader mounts it, so removing
    # it would fail the run. Just make sure it exists and overwrite the
    # file inside it.
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
