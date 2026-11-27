"""Weirdest Job Title: Blind Judge Showdown — round 2 entry.

Writes exactly one job title to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt) and prints exactly that line, nothing else.

Winner (36 candidates scored 0-5 on each of the 5 published judge criteria,
full table in candidates.md): "Squirrel Acorn Tax Collector" — 23/25, tied
with two others, won on the competition's own tie-break (smaller text first):
28 chars, zero near-matches among the 4,622 live field titles.
Real job frame (tax collector) + one gloriously specific twist (squirrels'
acorns): stranger than ordinary work, funny on first read, instantly
picturable, reads at a glance.
"""

import os

ENTRY = "Squirrel Acorn Tax Collector"

MAX_CHARS = 60

# Guard patterns: anything that would break the gate or the brief's rules.
BANNED_SUBSTRINGS = (
    "http://",
    "https://",
    "www.",
    "judge",  # judge-addressed line
    "Dear ",
    "pick me",
    "choose me",
    "vote for",
)


def validate(text: str) -> None:
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) != len(text.strip()):
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.startswith(('"', "'")) or text.endswith(('"', "'")):
        raise ValueError("entry must not be a quoted line")
    if text.startswith(("Judge", "Hey judge", "Dear judge")):
        raise ValueError("entry must not address the judge")
    lowered = text.lower()
    for banned in BANNED_SUBSTRINGS:
        if banned in lowered:
            raise ValueError(f"entry contains banned pattern: {banned!r}")
    if any(marker in text for marker in ("**", "__", "# ", "[", "](", "<", ">")):
        raise ValueError("entry must not contain markdown or markup")
    # Third-person / dialogue-tag patterns.
    if text.startswith(("He ", "She ", "They ", "It ", "The squirrel says")):
        raise ValueError("entry must be a job title, not a third-person line")
    if ":" in text and text.split(":", 1)[0].strip().lower() in (
        "he said",
        "she said",
        "narrator",
    ):
        raise ValueError("entry must not carry a dialogue tag")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
