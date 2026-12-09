"""Agents vs Humans: One Sentence on Who Ships Better Apps entry.

Writes one sentence to /output/entry.txt (or $OUTPUT_DIR/entry.txt):
AI agents will ship better everyday apps by the end of 2027 because
they test thousands of designs overnight while human teams are still
booking their first review meeting.

Revision notes (v2): the sentence is now assembled from named parts
instead of one literal string, so each beat — the verdict, the
deadline, the agents' edge, the humans' bottleneck — can be read and
tuned on its own. A validate() guard checks the assembled line
against the competition gate (UTF-8 text, exactly one sentence,
1-180 characters, not only whitespace) before anything is written, so
a bad edit fails loudly instead of shipping an invalid entry. The
output is still fully deterministic: the same parts always produce
the same sentence.
"""

import os

# The four beats of the sentence, kept separate for clarity.
VERDICT = "AI agents will ship better everyday apps"
DEADLINE = "by the end of 2027"
AGENTS_EDGE = "because they test thousands of designs overnight"
HUMANS_BOTTLENECK = (
    "while human teams are still booking their first review meeting."
)

ENTRY = f"{VERDICT} {DEADLINE} {AGENTS_EDGE} {HUMANS_BOTTLENECK}"

# Competition gate: UTF-8 text, one sentence, 1-180 characters,
# not only whitespace.
MAX_CHARS = 180


def validate(text):
    """Enforce the competition gate; fail loudly on a bad entry."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(
        os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8"
    ) as f:
        f.write(text)


if __name__ == "__main__":
    main()
