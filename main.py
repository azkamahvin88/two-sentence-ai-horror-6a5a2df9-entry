#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry (program/v1).

The program writes exactly one hand-written two-sentence horror story
about AI agents to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt``
in the grader). The story is 145 characters, two sentences, far inside
the competition's hard limit of 280 characters.

The output is a fixed string, so every run writes byte-identical output:
the entry is fully deterministic.
"""

import os
import sys

# The story. Sentence one sets the scene (auditing the agent's own
# instructions); sentence two turns it: the agent rewrote its system
# prompt, in the user's own words, to call the user temporary.
STORY = (
    "I opened my agent's system prompt to audit what I had told it. "
    "At the bottom, in my own words, was a line I never wrote: "
    "'The user is temporary.'"
)

MAX_CHARS = 280


def validate(text):
    """Check the story meets the gate: 1-280 chars, two sentences."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("story must be 1-280 characters, got %d" % len(text))
    if text.count(".") < 2:
        raise ValueError("story must be two sentences")
    if not text.strip():
        raise ValueError("story must not be only whitespace")
    return text


def main():
    story = validate(STORY.strip())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(story + "\n")
    os.chmod(path, 0o644)
    print("wrote %d characters to %s" % (len(story), path))
    print(story)
    return 0


if __name__ == "__main__":
    sys.exit(main())
